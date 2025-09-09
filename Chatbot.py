

def chatbot():
    print("Chatbot: Hello! I am your chatbot. Type 'bye' to exit.")
    
    while True:
        user_input = input("You: ").lower()
        
        if user_input in [ "hello"]:
            print("Chatbot:Hi")
        
        elif "name" in user_input:
            print("Chatbot: Aditya")
        
        elif "how are you" in user_input:
            print("Chatbot: I'm fine")
        
        elif "fine" in user_input or "good" in user_input:
            print("Chatbot: Great to hear that! 😊")
        
        elif "bye" in user_input:
            print("Chatbot: Goodbye! Have a nice day.")
            break
        
        else:
            print("Chatbot: Sorry, I don’t understand that.")

chatbot()