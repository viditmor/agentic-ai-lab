# agent.py

import datetime

# -------------------------------
# Input Handler
# -------------------------------
def get_user_input():
    return input("Enter your command: ").lower()


# -------------------------------
# Decision Logic
# -------------------------------
def decide_action(user_input):
    if "calculate" in user_input:
        return "calculate"
    elif "date" in user_input:
        return "date"
    elif "hello" in user_input:
        return "greet"
    
    # NEW: detect math expressions automatically
    elif any(op in user_input for op in ["+", "-", "*", "/"]):
        return "calculate"
    
    else:
        return "unknown"


# -------------------------------
# Action Execution
# -------------------------------
def perform_action(action, user_input):
    if action == "calculate":
        try:
            expression = user_input.replace("calculate", "").strip()
            result = eval(expression)
            return f"Result: {result}"
        except:
            return "Invalid calculation"

    elif action == "date":
        return f"Today's date is: {datetime.datetime.now()}"

    elif action == "greet":
        return "Hello! How can I help you?"

    else:
        return "Sorry, I don't understand."


# -------------------------------
# Main Agent Loop
# -------------------------------
def run_agent():
    while True:
        user_input = get_user_input()

        if user_input == "exit":
            print("Goodbye!")
            break

        action = decide_action(user_input)
        output = perform_action(action, user_input)

        print(output)


# Run the agent
if __name__ == "__main__":
    run_agent()
