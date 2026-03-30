# agent.py

from tools import calculator, get_weather, summarize
from llm_simulator import decide_tool_with_llm


# -------------------------------
# Input
# -------------------------------
def get_input():
    return input("Enter your command: ")


# -------------------------------
# Extract Data
# -------------------------------
def extract_data(tool, user_input):

    if tool == "calculator":
        return user_input

    elif tool == "weather":
        return user_input.split()[-1]

    elif tool == "summarize":
        return user_input.replace("summarize", "").strip()

    return None


# -------------------------------
# Execute Tool
# -------------------------------
def execute(tool, data):

    if tool == "calculator":
        return calculator(data)

    elif tool == "weather":
        return get_weather(data)

    elif tool == "summarize":
        return summarize(data)

    else:
        return "I don't understand."


# -------------------------------
# Main Agent
# -------------------------------
def run():

    while True:
        user_input = get_input()

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        # 🔥 LLM decides
        tool = decide_tool_with_llm(user_input)

        # Extract info
        data = extract_data(tool, user_input)

        # Execute
        output = execute(tool, data)

        # Logs (IMPORTANT)
        print(f"[Input]: {user_input}")
        print(f"[LLM Decision]: {tool}")
        print(f"[Output]: {output}")
        print("-" * 40)


if __name__ == "__main__":
    run()
