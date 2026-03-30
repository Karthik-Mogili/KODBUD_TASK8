'''
Task 8: Create a Simple Chatbot (CLI) 
Explanation: 
• Build a basic rule-based chatbot 
• Use if-elif statements to respond to greetings, FAQs, etc. 

'''

def chatbot():
    print("Chatbot 🤖: Hello! Type 'bye' to exit.")

    while True:
        user_input = input("You: ").lower()

        # Exit condition
        if user_input == "bye":
            print("Chatbot 🤖: Goodbye! Have a nice day 😊")
            break

        # Greetings
        elif user_input in ["hi", "hello", "hey"]:
            print("Chatbot 🤖: Hello! How can I help you?")

        # Asking name
        elif "your name" in user_input:
            print("Chatbot 🤖: I am a simple chatbot created using Python!")

        # Asking about weather
        elif "weather" in user_input:
            print("Chatbot 🤖: I can't check live weather yet, but it's always a good idea to carry an umbrella ☔")

        # Asking about time
        elif "time" in user_input:
            from datetime import datetime
            current_time = datetime.now().strftime("%H:%M:%S")
            print(f"Chatbot 🤖: Current time is {current_time}")

        # Help
        elif "help" in user_input:
            print("Chatbot 🤖: You can ask me about greetings, time, or basic questions!")

        # Default response
        else:
            print("Chatbot 🤖: Sorry, I don't understand that. Try asking something else!")

# Run chatbot
chatbot()