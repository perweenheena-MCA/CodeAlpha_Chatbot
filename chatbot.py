def chatbot():
    print("🤖 Chatbot: Hello! Ask me something (type 'bye' to exit)\n")

    while True:
        user = input("You: ").lower()

        if user == "bye":
            print("🤖 Chatbot: Goodbye!")
            break

        elif "hello" in user or "hi" in user:
            print("🤖 Chatbot: Hi there!")

        elif "how are you" in user:
            print("🤖 Chatbot: I'm just code, but I'm doing great!")

        elif "your name" in user:
            print("🤖 Chatbot: I'm your AI chatbot.")

        elif "internship" in user:
            print("🤖 Chatbot: This chatbot is part of CodeAlpha internship.")

        else:
            print("🤖 Chatbot: Sorry, I don't understand that.")

chatbot()