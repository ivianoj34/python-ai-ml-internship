
class KeywordResponder:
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

        return None


class FallbackResponder:
    def get_reply(self, message):
        return "Sorry, I don't understand your message."


class ChatBot:
    def __init__(self, responder):
        self.responder = responder
        self.history = []

    def add_message(self, message):
        self.history.append("User: " + message)

    def get_reply(self, message):
        reply = self.responder.get_reply(message)

        if reply is None:
            fallback = FallbackResponder()
            reply = fallback.get_reply(message)

        self.history.append("Bot: " + reply)
        return reply

    def show_history(self):
        print("\n--- CHAT HISTORY ---")
        if not self.history:
            print("No messages yet!")
        else:
            for message in self.history:
                print(message)


bot = ChatBot(KeywordResponder())

while True:
    print("\n--- PLUGGABLE CHATBOT MENU ---")
    print("1. Send Message")
    print("2. View History")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        message = input("You: ")
        bot.add_message(message)

        reply = bot.get_reply(message)
        print("Bot:", reply)

        if "bye" in message.lower():
            break

    elif choice == "2":
        bot.show_history()

    elif choice == "3":
        print("ChatBot closed!")
        break

    else:
        print("Invalid choice!")
