# tools.py

def calculator(expression):
    try:
        result = eval(expression)
        return f"Result: {result}"
    except:
        return "Invalid calculation"


def get_weather(city):
    return f"Weather in {city}: 30°C, Sunny"


def summarize(text):
    words = text.split()
    return "Summary: " + " ".join(words[:5]) + "..."
