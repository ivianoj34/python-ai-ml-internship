
from dataclasses import dataclass
from datetime import datetime


@dataclass
class Message:
    role: str
    content: str
    timestamp: str


class ChatBot:
    def __init__(self):
        self.history = []

    def add_message(self, role, content):
        time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        message = Message(role, content, time)
        self.history.append(message)

    def get_reply(self, message):
        message = message.lower()

        if "hello" in message or "hi" in message:
            return "Hello! How can I help you?"

        elif "name" in message:
            return "I am a Python ChatBot."

        elif "how are you" in message:
            return "I am doing great!"

        elif "bye" in message:
            return "Goodbye! Have a nice day!"

        else:
            return "Sorry, I don't understand."


bot = ChatBot()

while True:
    print("\n--- CHATBOT MENU ---")
    print("1. Send Message")
    print("2. View Chat History")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        user_msg = input("You: ")

        bot.add_message("User", user_msg)

        reply = bot.get_reply(user_msg)
        print("Bot:", reply)

        bot.add_message("Bot", reply)

        if "bye" in user_msg.lower():
            break

    elif choice == "2":
        print("\n--- CHAT HISTORY ---")

        if not bot.history:
            print("No messages yet!")
        else:
            for msg in bot.history:
                print(msg.timestamp, "|", msg.role, ":", msg.content)

    elif choice == "3":
        print("ChatBot closed!")
        break

    else:
        print("Invalid choice!")
