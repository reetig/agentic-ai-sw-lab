# day2/agent.py
from tools import calculator, get_weather, summarize_text

def identify_tool(query: str):
    query_lower = query.lower()
    if any(op in query for op in ["+", "-", "*", "/"]) or "calculate" in query_lower:
        return "calculator"
    elif "weather" in query_lower:
        return "weather"
    elif "summarize" in query_lower or "summary" in query_lower:
        return "summarize"
    else:
        return "unknown"

def extract_argument(tool: str, query: str) -> str:
    if tool == "calculator":
        return query.lower().replace("calculate", "").strip()
    elif tool == "weather":
        return query.lower().replace("weather", "").replace("in", "").replace("for", "").strip()
    elif tool == "summarize":
        return query.lower().replace("summarize", "").replace("summary of", "").strip()
    return query

def run_agent():
    print("=== Tool-Using Agent ===")
    print("Tools: calculator, weather, summarize")
    print("Type 'exit' to quit\n")

    while True:
        query = input("You: ").strip()
        if query.lower() == "exit":
            print("Goodbye!")
            break

        tool = identify_tool(query)
        argument = extract_argument(tool, query)

        if tool == "calculator":
            response = calculator(argument)
        elif tool == "weather":
            response = get_weather(argument)
        elif tool == "summarize":
            response = summarize_text(argument)
        else:
            response = "I don't know how to handle that. Try: calculate, weather, or summarize."

        print(f"Agent [{tool}]: {response}\n")

if __name__ == "__main__":
    run_agent()