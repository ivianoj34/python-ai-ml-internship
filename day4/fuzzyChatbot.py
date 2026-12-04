responses = {
    "hello": "Hello! How are you?",
    "hi": "Hi! Welcome.",
    "how are you": "I am fine. Thank you!",
    "name": "I am a Python chatbot.",
    "help": "I am here to help you.",
    "bye": "Goodbye!"
}

while True:
    user = input("You: ").lower()

    if "bye" in user:
        print("Bot: Goodbye!")
        break

    found = False

    for keyword in responses:
        if keyword in user:
            print("Bot:", responses[keyword])
            found = True
            break

    if not found:
        print("Bot: Sorry, I don't understand.")