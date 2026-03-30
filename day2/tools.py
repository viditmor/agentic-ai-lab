# tools.py

import datetime

# -------------------------------
# Calculator Tool
# -------------------------------
def calculator(expression):
    try:
        result = eval(expression)
        return f"Result: {result}"
    except:
        return "Invalid calculation"


# -------------------------------
# Weather Tool (Mock)
# -------------------------------
def get_weather(city):
    # Mock data (no API needed)
    return f"Weather in {city}: 30°C, Sunny"


# -------------------------------
# Text Summarizer Tool
# -------------------------------
def summarize(text):
    # Simple summarizer (first 5 words)
    words = text.split()
    summary = " ".join(words[:5])
    return f"Summary: {summary}..."
