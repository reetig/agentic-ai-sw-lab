# day3/agent.py
import os
import json
from groq import Groq
from dotenv import load_dotenv
from tools import calculator, get_weather, summarize_text

load_dotenv(dotenv_path="../.env")

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SYSTEM_PROMPT = """You are a helpful agent. Given a user query, decide which tool to use.
You must respond ONLY with a JSON object in this exact format:
{
  "tool": "<calculator|weather|summarize|none>",
  "argument": "<the relevant argument for the tool>"
}
Do not explain. Do not use markdown. Just return the raw JSON."""

LOG_FILE = "agent_log.txt"

def log(entry: str):
    with open(LOG_FILE, "a") as f:
        f.write(entry + "\n")

def decide_tool(query: str) -> dict:
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": query}
        ],
        max_tokens=200
    )
    raw = response.choices[0].message.content.strip()
    # Strip markdown fences just in case
    raw = raw.replace("```json", "").replace("```", "").strip()
    return json.loads(raw)

def run_agent():
    print("=== LLM-Based Agent (Groq + LLaMA3) ===")
    print("Type 'exit' to quit\n")

    while True:
        query = input("You: ").strip()
        if query.lower() == "exit":
            print("Goodbye!")
            break

        print("Thinking...")
        decision = decide_tool(query)
        tool = decision.get("tool", "none")
        argument = decision.get("argument", "")

        if tool == "calculator":
            output = calculator(argument)
        elif tool == "weather":
            output = get_weather(argument)
        elif tool == "summarize":
            output = summarize_text(argument)
        else:
            output = "I'm not sure how to help with that."

        print(f"Agent [{tool}]: {output}\n")

        log_entry = f"INPUT: {query} | TOOL: {tool} | ARGUMENT: {argument} | OUTPUT: {output}"
        log(log_entry)

if __name__ == "__main__":
    run_agent()