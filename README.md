# ieka-v2

A Discord chatbot using an OpenAI-compatible LLM endpoint.

1. Install dependencies with `python -m pip install -r requirements.txt`.
2. Copy `.env.example` to `.env` and set `BOT_API_KEY` to your own bot token. Never commit `.env`.
3. Run Ollama and set `LLM_MODEL` to an installed stock model. For OpenRouter instead, set its chat completions URL, the model ID and `LLM_API_KEY`.
4. Enable Message Content Intent in the Discord Developer Portal and run `python -X utf8 main.py`. Send a message beginning with `!` in a channel the bot can see and reply in.

Optional local system prompts go under the ignored `src/context_files/` directory. Do not commit private prompts, conversation exports or logs. The bot keeps recent conversation context in memory and sends it to the configured provider when answering.