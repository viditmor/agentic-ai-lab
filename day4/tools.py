# tools.py

def calculate_average(numbers):
    if len(numbers) == 0:
        return 0
    return sum(numbers) / len(numbers)


def summarize(text):
    return "Summary: " + text
