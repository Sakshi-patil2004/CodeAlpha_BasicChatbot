def chatbot():
    print("🤖 ChatBot: Hello! I'm your simple chatbot.")
    print("Type 'bye' to end the conversation.\n")

    while True:
        user = input("You: ").lower().strip()

        if user == "hello":
            print("Bot: Hi! Nice to meet you.")

        elif user == "how are you":
            print("Bot: I'm doing great! Thanks for asking.")

        elif user == "what is your name":
            print("Bot: My name is CodeAlpha ChatBot.")

        elif user == "who created you":
            print("Bot: I was created using Python.")

        elif user == "help":
            print("Bot: You can say hello, how are you, what is your name, who created you, or bye.")

        elif user == "bye":
            print("Bot: Goodbye! Have a great day.")
            break

        else:
            print("Bot: Sorry, I don't understand that.")

# Run the chatbot
chatbot()