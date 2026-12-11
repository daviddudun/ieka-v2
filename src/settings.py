import os

from src.config import Config

BOT_API_KEY = os.getenv("BOT_API_KEY")
LLM_API_KEY = "ollama" if Config.API_URL == Config.OLLAMA_API_URL else os.getenv("LLM_API_KEY")

if not BOT_API_KEY:
    raise RuntimeError("Missing BOT_API_KEY")
if not LLM_API_KEY:
    raise RuntimeError("Missing LLM_API_KEY")