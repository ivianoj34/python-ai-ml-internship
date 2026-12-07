import os
from dotenv import load_dotenv

# Loads values from the local .env file.
load_dotenv()

bot_name = os.getenv("BOT_NAME", "My Chatbot")
print("Bot name:", bot_name)
