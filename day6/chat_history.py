import json

HISTORY_FILE = "chat_history.json"

def save_history(history):
    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)
    print("Chat history saved.")

def load_history():
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        print("History file not found. Starting with an empty history.")
        return []
    except json.JSONDecodeError:
        print("History file contains corrupted JSON. Starting with an empty history.")
        return []

def main():
    history = load_history()
    while True:
        print("\\n--- CHAT HISTORY ---")
        print("1. Add message\\n2. View history\\n3. Save history\\n4. Reload history\\n5. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            history.append(input("Enter message: "))
            print("Message added.")
        elif choice == "2":
            if history:
                for number, message in enumerate(history, 1):
                    print(number, message)
            else:
                print("No messages.")
        elif choice == "3":
            save_history(history)
        elif choice == "4":
            history = load_history()
            print("History loaded.")
        elif choice == "5":
            save_history(history)
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
