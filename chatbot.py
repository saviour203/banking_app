# chatbot.py
def chatbot():
    print("Hello! i'm Chatbot. Type 'bye' to exit.")
    while True:
        user = input("You: ").lower()
        if "hello" in user:
            print("Bot: Hi there! ")
        elif "how are you" in user:
            print("Bot: i'm doing great, thanks! How about you? ")
        elif "bye" in user:
            print("Bot: Goodbye Have a nice day!")
            break
        else:
            print("Bot: Sorry, i don't understand that.")
            # Run it
            chatbot()
            