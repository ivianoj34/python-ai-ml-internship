import argparse
from bot import get_reply
from storage import load_history, save_history
from utils import get_bot_name

def main():
    parser = argparse.ArgumentParser(description="Simple command-line chatbot")
    parser.add_argument("--name", default=None, help="Set the chatbot name")
    parser.add_argument("--history-file", default="chat_history.json",
                        help="Path to the chat history JSON file")
    args = parser.parse_args()

    bot_name = args.name or get_bot_name()
    history = load_history(args.history_file)

    print(f"{bot_name} is ready. Type 'exit' to stop.")
    while True:
        message = input("You: ")
        reply = get_reply(message, bot_name)
        print(f"{bot_name}: {reply}")
        history.append({"user": message, "bot": reply})
        save_history(history, args.history_file)
        if message.lower().strip() in ("exit", "quit", "bye"):
            break

if __name__ == "__main__":
    main()
