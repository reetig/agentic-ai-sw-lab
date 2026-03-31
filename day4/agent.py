# day4/agent.py
import os
import json
import re
from groq import Groq
from dotenv import load_dotenv

load_dotenv(dotenv_path="../.env")

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

PLANNER_PROMPT = """You are a planning agent. Given a user task, break it into clear sequential steps.
Return ONLY a raw JSON array, no markdown, no explanation, like this:
[
  {"step": 1, "action": "extract_numbers", "description": "Extract numbers from the query"},
  {"step": 2, "action": "compute_average", "description": "Compute the average"},
  {"step": 3, "action": "summarize", "description": "Summarize the result"}
]
Only use these actions: extract_numbers, compute_average, sort_numbers, summarize, count_items"""

def plan_steps(query: str) -> list:
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": PLANNER_PROMPT},
            {"role": "user", "content": query}
        ],
        max_tokens=500
    )
    raw = response.choices[0].message.content.strip()
    raw = raw.replace("```json", "").replace("```", "").strip()
    return json.loads(raw)

def extract_numbers(query: str) -> list:
    numbers = re.findall(r'\d+\.?\d*', query)
    return [float(n) for n in numbers]

def compute_average(numbers: list) -> float:
    return sum(numbers) / len(numbers) if numbers else 0

def sort_numbers(numbers: list) -> list:
    return sorted(numbers)

def count_items(numbers: list) -> int:
    return len(numbers)

def summarize(data, query: str) -> str:
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{
            "role": "user",
            "content": f"Write a one-sentence summary of this result for the task '{query}': {data}"
        }],
        max_tokens=200
    )
    return response.choices[0].message.content.strip()

def execute_steps(steps: list, query: str):
    print("\n📋 Execution Plan:")
    for s in steps:
        print(f"  Step {s['step']}: {s['description']}")

    print("\n⚙️  Running Steps:\n")
    context = {"query": query, "numbers": [], "result": None}

    for step in steps:
        action = step["action"]
        print(f"→ Step {step['step']}: {step['description']}")

        if action == "extract_numbers":
            context["numbers"] = extract_numbers(query)
            print(f"  Extracted numbers: {context['numbers']}")

        elif action == "compute_average":
            context["result"] = compute_average(context["numbers"])
            print(f"  Average: {context['result']}")

        elif action == "sort_numbers":
            context["numbers"] = sort_numbers(context["numbers"])
            print(f"  Sorted: {context['numbers']}")

        elif action == "count_items":
            context["result"] = count_items(context["numbers"])
            print(f"  Count: {context['result']}")

        elif action == "summarize":
            data = context.get("result") or context.get("numbers")
            summary = summarize(data, query)
            print(f"  Summary: {summary}")
            context["summary"] = summary

        print()

    return context

def run_agent():
    print("=== Multi-Step Planning Agent (Groq + LLaMA3) ===")
    print("Type 'exit' to quit\n")

    while True:
        query = input("You: ").strip()
        if query.lower() == "exit":
            print("Goodbye!")
            break

        print("\n🧠 Planning steps...")
        steps = plan_steps(query)
        execute_steps(steps, query)

if __name__ == "__main__":
    run_agent()