# Assignment 2: Tool-Using Agent

## Approach
Modular tool-based agent. Tools are defined in tools.py and selected by agent.py based on input.

## Tools
- `calculator` — evaluates math expressions
- `weather` — returns mocked weather info
- `summarize` — truncates long text into a short summary

## How to Run
```bash
python agent.py
```

## Example Inputs
- `calculate 10 * 5`
- `weather in Mumbai`
- `summarize the quick brown fox jumped over the lazy dog near the river bank`