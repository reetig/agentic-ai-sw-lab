# day3/tools.py
def calculator(expression: str) -> str:
    try:
        return f"Result: {eval(expression)}"
    except Exception as e:
        return f"Error: {str(e)}"

def get_weather(city: str) -> str:
    mock_data = {
        "mumbai": "28°C, Humid, Partly Cloudy",
        "delhi": "35°C, Hot, Clear Sky",
        "london": "15°C, Cool, Rainy",
        "new york": "22°C, Mild, Sunny",
    }
    return mock_data.get(city.lower().strip(), f"No data for '{city}'")

def summarize_text(text: str) -> str:
    words = text.split()
    if len(words) <= 15:
        return f"Summary: {text}"
    return "Summary: " + " ".join(words[:15]) + "..."