# Simple Chatbot using Dictionaries and Lists in Python

# Base knowledge for known questions
knowledge_base = {
    "how are you": "I'm just a bot, but I'm doing fine! How about you?",
    "what is your name": "I am PyBot, your Python assistant!",
    "who made you": "I was created by a Python programmer."
}

# To store user info like name
user_data = {}

def get_user_name():
    """Ask for and store the user's name if not already stored."""
    if "name" not in user_data:
        name = input("I don't know your name yet. What's your name? ")
        user_data["name"] = name
        print(f"Nice to meet you, {name}!")
    else:
        print(f"Welcome back, {user_data['name']}!")

def perform_math(operation, num1, num2):
    """Perform addition or subtraction."""
    if operation == "add":
        return num1 + num2
    elif operation == "subtract":
        return num1 - num2
    else:
        return "Sorry, I can only add or subtract."

def chatbot():
    """Main chatbot loop."""
    print("Hello! I'm PyBot. Type 'exit' to end the chat.")
    get_user_name()

    while True:
        user_input = input("> ").strip().lower()

        if user_input == "exit":
            print("Goodbye! Have a great day.")
            break

        # Check for math commands
        if user_input.startswith("add "):
            try:
                _, a, b = user_input.split()
                a, b = int(a), int(b)
                print(f"The sum is: {perform_math('add', a, b)}")
            except:
                print("Please use format: add num1 num2")
            continue

        if user_input.startswith("subtract "):
            try:
                _, a, b = user_input.split()
                a, b = int(a), int(b)
                print(f"The result is: {perform_math('subtract', a, b)}")
            except:
                print("Please use format: subtract num1 num2")
            continue

        # Check knowledge base
        if user_input in knowledge_base:
            print(knowledge_base[user_input])
        else:
            print("Hmm, I don't know the answer to that.")

# Run the chatbot
chatbot()