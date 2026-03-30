# llm_simulator.py

def decide_tool_with_llm(user_input):
    """
    Simulates LLM reasoning
    Returns tool name based on understanding
    """

    user_input = user_input.lower()

    # Simulated "thinking"
    if "weather" in user_input:
        return "weather"

    elif "summarize" in user_input:
        return "summarize"

    elif any(op in user_input for op in ["+", "-", "*", "/"]):
        return "calculator"

    else:
        return "unknown"
