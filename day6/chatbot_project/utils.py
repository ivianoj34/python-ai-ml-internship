import os
from dotenv import load_dotenv

def get_bot_name():
    load_dotenv()
    return os.getenv("BOT_NAME", "My Chatbot")
