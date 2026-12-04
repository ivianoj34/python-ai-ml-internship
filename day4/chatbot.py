responses = {
    "hello": "Hello! How are you?",
    "hi": "Hi! Welcome.",
    "how are you": "I am fine. How can I help you?",
    "name": "I am a Python chatbot.",
    "help": "How can I assist you?",
    "bye": "Goodbye! Have a nice day."
}

while True:
    user = input("You: ").lower()

    if user == "bye":
        print("Bot:", responses["bye"])
        break

    if user in responses:
        print("Bot:", responses[user])
    else:
        print("Bot: Sorry, I don't understand.")