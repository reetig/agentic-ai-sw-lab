# day2/tools.py
import datetime

def calculator(expression: str) -> str:
    try:
        result = eval(expression)
        return f"Result: {result}"
    except Exception as e:
        return f"Error: {str(e)}"

def get_weather(city: str) -> str:
    # Mocked weather data
    mock_data = {
        "mumbai": "28°C, Humid, Partly Cloudy",
        "delhi": "35°C, Hot, Clear Sky",
        "london": "15°C, Cool, Rainy",
        "new york": "22°C, Mild, Sunny",
    }
    city = city.lower().strip()
    return mock_data.get(city, f"Weather data not available for '{city}'")

def summarize_text(text: str) -> str:
    words = text.split()
    if len(words) <= 15:
        return f"Summary: {text}"
    summary = " ".join(words[:15]) + "..."
    return f"Summary ({len(words)} words → 15): {summary}"