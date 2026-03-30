# planner.py

import re

def create_plan(user_input):
    plan = []

    if "average" in user_input:
        plan.append("extract_numbers")
        plan.append("calculate_average")

    if "summarize" in user_input:
        plan.append("summarize")

    return plan


def extract_numbers(text):
    numbers = re.findall(r'\d+', text)
    return [int(n) for n in numbers]
