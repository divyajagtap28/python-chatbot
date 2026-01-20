import os
import datetime

def chatbot():

    base_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(base_dir, "chat_history.txt")

    
    hour = datetime.datetime.now().hour
    if hour < 12:
        greeting = "Good Morning"
    elif hour < 18:
        greeting = "Good Afternoon"
    else:
        greeting = "Good Evening"

    print(f"Chatbot: {greeting}! I am your simple chatbot.")

    name = input("Chatbot: What's your name? ")
    print(f"Chatbot: Nice to meet you, {name} ")

    with open("chat_history.txt", "a",encoding="utf-8") as file:
        file.write(f"\n--- Chat started with {name} at {datetime.datetime.now()} ---\n")

    while True:
        user_input = input("You: ").lower()

        if user_input == "bye":
            response = "Bye! Have a great day 😊"
            print("Chatbot:", response)

            with open("chat_history.txt", "a",encoding="utf-8") as file:
                file.write(f"You: {user_input}\n")
                file.write(f"Chatbot: {response}\n")

            break

        if "hello" in user_input or "hi" in user_input:
            response = f"Hello! How can I help you?"

        elif "name" in user_input:
            response = "I am a simple Python chatbot."

        elif "college" in user_input:
            response = "Which college information do you need?"

        elif "admission" in user_input:
            response = "Admissions usually start in June every year."

        elif "fees" in user_input or "fee" in user_input:
            response = "The annual fee is around ₹90,000."

        elif "courses" in user_input:
            response = "Our college offers CSE, IT, ECE, Mechanical, and more."

        else:
            response = "Sorry, I don’t understand that. Try asking something else."

        print("Chatbot:", response)

        
        with open("chat_history.txt", "a",encoding="utf-8") as file:
            file.write(f"You: {user_input}\n")
            file.write(f"Chatbot: {response}\n")


chatbot()
