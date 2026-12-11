import os

from dotenv import load_dotenv

load_dotenv()


class Config:
    """Bot configuration constants."""
    
    # Queue settings
    QUEUE_MAX_SIZE = 8
    COOLDOWN_SECONDS = 0
    
    # History settings
    HISTORY_SIZE = 10  # Number of messages to keep in history
    MAX_HISTORY_CHARS = 10000  # Maximum characters for history context
    
    # LLM settings
    OLLAMA_API_URL = "http://127.0.0.1:11434/v1/chat/completions"
    OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"
    API_URL = os.getenv("LLM_API_URL", OPENROUTER_API_URL)
    DEFAULT_MODEL = "qwen3.5:35b-a3b-q4_K_M" if API_URL == OLLAMA_API_URL else "google/gemini-2.0-flash-lite-001"
    MODEL = os.getenv("LLM_MODEL", DEFAULT_MODEL)
    
    # Context file path
    CHATBOT_CONTEXT_FILEPATH = os.getenv("CHATBOT_CONTEXT_FILEPATH", "src/context_files/chatbot_context.txt")
    AGENT_TOOLS_CONTEXT_FILEPATH = "src/context_files/agent_tools_context.txt"