def get_reply(message, bot_name):
    text = message.lower().strip()
    if text in ("hi", "hello", "hey"):
        return f"Hello! I am {bot_name}."
    if "how are you" in text:
        return "I am doing well. Thanks for asking!"
    if text in ("bye", "exit", "quit"):
        return "Goodbye!"
    return "Sorry, I do not understand that yet."
