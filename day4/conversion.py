conversation = []

while True:
    user = input("You: ")

    if user.lower() == "bye":
        break

    conversation.append({
        "role": "user",
        "content": user
    })

    reply = "I received your message."

    print("Bot:", reply)

    conversation.append({
        "role": "assistant",
        "content": reply
    })

print("\nConversation History:")

for message in conversation:
    print(message)