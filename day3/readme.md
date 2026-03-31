# Assignment 3: LLM-Based Agent (Groq + LLaMA3)

## Approach
Uses Groq's free API with the LLaMA3-8b model as the agent's brain.
The LLM reads the user's natural language query and decides which tool
to call and with what argument, returning a structured JSON decision.

## Project Structure
```
day3/
├── agent.py       # Main agent — calls Groq LLM, parses decision, runs tool
├── tools.py       # Three tools: calculator, weather, summarize
├── agent_log.txt  # Auto-generated log of all interactions
└── README.md
```

## Setup
Add this to your `.env` file in the root folder:
```
GROQ_API_KEY=your_key_here
```

Install dependencies:
```bash
pip install groq python-dotenv
```

## How to Run
```bash
cd day3
python agent.py
```

## Tools Available
| Tool | What it does |
|---|---|
| `calculator` | Evaluates a math expression |
| `weather` | Returns mocked weather for a city |
| `summarize` | Shortens long text to 15 words |

## Example Inputs & Expected Outputs

### Calculator
```
You: what is 25 multiplied by 4
Thinking...
Agent [calculator]: Result: 100.0
```

### Weather
```
You: whats the weather in mumbai
Thinking...
Agent [weather]: 28°C, Humid, Partly Cloudy
```

### Summarize
```
You: summarize this - Artificial intelligence is transforming industries across the globe by automating tasks
Thinking...
Agent [summarize]: Summary: Artificial intelligence is transforming industries across the globe by automating...
```

### Unknown
```
You: who won the cricket match
Thinking...
Agent [none]: I'm not sure how to help with that.
```

## Logs
Every interaction is automatically saved to `agent_log.txt`:
```
INPUT: whats the weather in mumbai | TOOL: weather | ARGUMENT: mumbai | OUTPUT: 28°C, Humid, Partly Cloudy
```