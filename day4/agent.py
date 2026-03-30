# agent.py

from tools import calculate_average, summarize
from planner import create_plan, extract_numbers


def run():

    while True:
        user_input = input("Enter your command: ")

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        # Step 1: Create plan
        plan = create_plan(user_input)
        print(f"[Plan]: {plan}")

        data = None
        result = None

        # Step 2: Execute plan
        for step in plan:

            if step == "extract_numbers":
                data = extract_numbers(user_input)
                print(f"[Extracted Numbers]: {data}")

            elif step == "calculate_average":
                result = calculate_average(data)
                print(f"[Average]: {result}")

            elif step == "summarize":
                result = summarize(f"The average is {result}")
                print(f"[Summary]: {result}")

        print("-" * 40)


if __name__ == "__main__":
    run()
