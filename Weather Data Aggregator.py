def analyze_weather(weather):
    hottest = max(weather, key=lambda x: x["temp"])
    avg_temp = sum(day["temp"] for day in weather) / len(weather)
    rainy_days = sum(day["rain"] for day in weather)

    return {
        "hottest_day": hottest["day"],
        "average_temperature": round(avg_temp, 2),
        "rainy_days": rainy_days
    }

if __name__ == "__main__":
    # Sample weather data
    weather_data = [
        {"day": "Monday", "temp": 25, "rain": 0},
        {"day": "Tuesday", "temp": 28, "rain": 1},
        {"day": "Wednesday", "temp": 30, "rain": 0},
        {"day": "Thursday", "temp": 22, "rain": 1},
        {"day": "Friday", "temp": 26, "rain": 0},
        {"day": "Saturday", "temp": 24, "rain": 1},
        {"day": "Sunday", "temp": 27, "rain": 0}
    ]
    
    analysis = analyze_weather(weather_data)
    
    print("Weather Data Analysis:")
    print(f"Hottest Day: {analysis['hottest_day']}")
    print(f"Average Temperature: {analysis['average_temperature']}°C")
    print(f"Total Rainy Days: {analysis['rainy_days']}")
