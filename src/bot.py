import discord
import asyncio
from src.chatbot import ChatbotClient
from src.settings import BOT_API_KEY
from src.config import Config
from src.conversation_history import ConversationHistory

class DiscordBot:
    """Main Discord bot class."""
    
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        
        self.client = discord.Client(intents=intents)
        self.llm = ChatbotClient()
        self.history = ConversationHistory()
        
        self.request_queue = asyncio.Queue(maxsize=Config.QUEUE_MAX_SIZE)
        self.processing_lock = asyncio.Lock()
        self.worker_task = None
        
        self._register_events()
    
    def _register_events(self):
        """Register Discord event handlers."""
        self.client.event(self.on_ready)
        self.client.event(self.on_message)
    
    async def on_ready(self):
        """Called when the bot is ready."""
        print(f"Logged in as {self.client.user}")
        if self.worker_task is None or self.worker_task.done():
            self.worker_task = asyncio.create_task(self.queue_worker())
    
    async def on_message(self, message: discord.Message):
        """Handle incoming messages."""
        # Ignore bot messages
        if message.author.bot:
            return
        
        # Check if message starts with command prefix
        if not message.content.startswith("!"):
            return
        
        command_content = message.content[1:].strip()
        
        # Handle special commands
        if command_content.lower() == "clear":
            self.history.clear_history(message.channel.id)
            await message.reply("🗑️ Conversation history cleared!")
            return
        
        try:
            self.request_queue.put_nowait((message, command_content))
        except asyncio.QueueFull:
            await message.reply("I'm busy and my queue is full. Please try again in a moment.")

    async def queue_worker(self):
        """Process messages from the queue."""
        while True:
            message, user_prompt = await self.request_queue.get()
            
            async with self.processing_lock:
                try:
                    self.history.add_message(
                        message.channel.id,
                        message.author.name,
                        user_prompt,
                    )
                    history = self.history.get_history(message.channel.id)
                    
                    response = await asyncio.to_thread(
                        self.llm.get_response,
                        history
                    )

                    
                    # Add bot response to history
                    self.history.add_message(
                        message.channel.id,
                        self.client.user.name,
                        response,
                        is_bot=True
                    )
                    
                    
                    # Step 5: Send response in chunks if > 2000 characters
                    if response and response.strip():  # only send if non-empty
                        max_len = 2000
                        for i in range(0, len(response), max_len):
                            chunk = response[i:i + max_len]
                            await message.reply(chunk)
                    else:
                        # fallback if the LLM returned empty
                        fallback_msg = "THE AI RETURNED AN EMPTY STRING. I WISH I KNEW WHY. 😭"
                        await message.reply(fallback_msg)
                        print("Warning: attempted to send empty message")
                                    
                    
                except Exception as e:
                    print(f"Error processing message: {e}")
                    import traceback
                    traceback.print_exc()
                    try:
                        await message.reply("❌ Something went wrong.")
                    except discord.HTTPException:
                        print("Could not send the error reply.")
                
                finally:
                    await asyncio.sleep(Config.COOLDOWN_SECONDS)
                    self.request_queue.task_done()
    
    def run(self):
        """Start the bot."""
        assert BOT_API_KEY is not None
        self.client.run(BOT_API_KEY)