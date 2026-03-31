# day1/agent.py
import datetime

def get_input():
    return input("You: ").strip().lower()

def identify_intent(query):
    if "calculate" in query or "+" in query or "-" in query or "*" in query or "/" in query:
        return "calculate"
    elif "date" in query or "time" in query:
        return "datetime"
    elif "hello" in query or "hi" in query:
        return "greet"
    else:
        return "unknown"

def execute_action(intent, query):
    if intent == "calculate":
        try:
            # Extract the math expression from the query
            expression = query.replace("calculate", "").strip()
            result = eval(expression)
            return f"Result: {result}"
        except:
            return "Sorry, I couldn't compute that."

    elif intent == "datetime":
        now = datetime.datetime.now()
        return f"Current date and time: {now.strftime('%Y-%m-%d %H:%M:%S')}"

    elif intent == "greet":
        return "Hello! How can I help you today?"

    else:
        return "I didn't understand that. Try: calculate, date, or hello."

def run_agent():
    print("=== Rule-Based Agent ===")
    print("Type 'exit' to quit\n")
    while True:
        query = get_input()
        if query == "exit":
            print("Goodbye!")
            break
        intent = identify_intent(query)
        response = execute_action(intent, query)
        print(f"Agent: {response}\n")

if __name__ == "__main__":
    run_agent()