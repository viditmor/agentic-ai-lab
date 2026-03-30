# agent.py

from tools import calculator, get_weather, summarize

# -------------------------------
# Input Handler
# -------------------------------
def get_user_input():
    return input("Enter your command: ").lower()


# -------------------------------
# Decision Logic
# -------------------------------
def decide_tool(user_input):

    if "weather" in user_input:
        return "weather"

    elif "summarize" in user_input:
        return "summarize"

    elif "calculate" in user_input or any(op in user_input for op in ["+", "-", "*", "/"]):
        return "calculator"

    else:
        return "unknown"


# -------------------------------
# Extract Data
# -------------------------------
def extract_data(tool, user_input):

    if tool == "calculator":
        return user_input.replace("calculate", "").strip()

    elif tool == "weather":
        words = user_input.split()
        return words[-1]   # last word = city

    elif tool == "summarize":
        return user_input.replace("summarize", "").strip()

    return None


# -------------------------------
# Execute Tool
# -------------------------------
def execute_tool(tool, data):

    if tool == "calculator":
        return calculator(data)

    elif tool == "weather":
        return get_weather(data)

    elif tool == "summarize":
        return summarize(data)

    else:
        return "Sorry, I don't understand."


# -------------------------------
# Main Agent
# -------------------------------
def run_agent():
    while True:
        user_input = get_user_input()

        if user_input == "exit":
            print("Goodbye!")
            break

        tool = decide_tool(user_input)
        data = extract_data(tool, user_input)
        output = execute_tool(tool, data)

        print(f"[Tool Used: {tool}]")
        print(output)


if __name__ == "__main__":
    run_agent()
