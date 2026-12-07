def get_response(message):
    message = message.lower().strip()

    if message in ("hello", "hi", "hey"):
        return "Hi!"
    elif message == "how are you":
        return "I'm fine, thanks!"
    elif message == "what is your name":
        return "I'm PyBot, a simple chatbot."
    elif message in ("bye", "goodbye", "exit"):
        return "Goodbye!"
    else:
        return "Sorry, I don't understand that."


def main():
    print("Chatbot started. Try: hello, how are you, what is your name, bye")

    while True:
        user = input("You: ")
        reply = get_response(user)
        print("Bot:", reply)
        if reply == "Goodbye!":
            break


if __name__ == "__main__":
    main()
