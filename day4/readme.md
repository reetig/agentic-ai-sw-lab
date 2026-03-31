# Assignment 4: Multi-Step Planning Agent (Groq + LLaMA3)

## Approach
Uses Groq's free API with LLaMA3-8b to decompose complex tasks into steps.
Each step maps to an action function. Steps execute sequentially, passing
results as context to the next step. Intermediate outputs are shown after each step.

## Project Structure
```
day4/
├── agent.py    # Planner + executor + all action functions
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
cd day4
python agent.py
```

## Available Actions
| Action | What it does |
|---|---|
| `extract_numbers` | Pulls all numbers from the query |
| `compute_average` | Calculates average of extracted numbers |
| `sort_numbers` | Sorts numbers in ascending order |
| `count_items` | Counts how many numbers were found |
| `summarize` | Generates a one-sentence Groq-powered summary |

## Example Inputs & Expected Outputs

### Example 1
```
You: Find the average of 5, 10, 15 and summarize the result

🧠 Planning steps...

📋 Execution Plan:
  Step 1: Extract numbers from the query
  Step 2: Compute the average
  Step 3: Summarize the result

⚙️  Running Steps:

→ Step 1: Extract numbers from the query
  Extracted numbers: [5.0, 10.0, 15.0]

→ Step 2: Compute the average
  Average: 10.0

→ Step 3: Summarize the result
  Summary: The average of 5, 10, and 15 is 10.
```

### Example 2
```
You: Sort these numbers and count them: 42, 7, 19, 3

📋 Execution Plan:
  Step 1: Extract numbers from the query
  Step 2: Sort the numbers
  Step 3: Count the items

⚙️  Running Steps:

→ Step 1: Extract numbers from the query
  Extracted numbers: [42.0, 7.0, 19.0, 3.0]

→ Step 2: Sort the numbers
  Sorted: [3.0, 7.0, 19.0, 42.0]

→ Step 3: Count the items
  Count: 4
```