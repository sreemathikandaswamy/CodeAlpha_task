def chatbot():
    print("Simple Chatbot")
chatbot()
while True:
    convo=input("Enter your message:").lower()
    if convo=="hello":
        print("Hi!")
    elif convo=="how are you":
        print("I am fine, thank you!")
    elif convo=="bye":
        print("Goodbye!")
        break
    else:
        print("Sorry, I didn't understand that")


