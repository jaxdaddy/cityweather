# -*- coding: utf-8 -*-
import requests
from datetime import datetime
from rich.console import Console
from rich.table import Table

def get_weather(latitude, longitude):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current_weather=true"
    response = requests.get(url)
    data = response.json()
    return data["current_weather"]["temperature"], data["current_weather"]["weathercode"]

def weather_code_to_description(code):
    weather_codes = {
        0: "Clear sky",
        1: "Mainly clear",
        2: "Partly cloudy",
        3: "Overcast",
        45: "Fog",
        48: "Depositing rime fog",
        51: "Drizzle: Light intensity",
        53: "Drizzle: Moderate intensity",
        55: "Drizzle: Dense intensity",
        56: "Freezing Drizzle: Light intensity",
        57: "Freezing Drizzle: Dense intensity",
        61: "Rain: Slight intensity",
        63: "Rain: Moderate intensity",
        65: "Rain: Heavy intensity",
        66: "Freezing Rain: Light intensity",
        67: "Freezing Rain: Heavy intensity",
        71: "Snow fall: Slight intensity",
        73: "Snow fall: Moderate intensity",
        75: "Snow fall: Heavy intensity",
        77: "Snow grains",
        80: "Rain showers: Slight intensity",
        81: "Rain showers: Moderate intensity",
        82: "Rain showers: Violent intensity",
        85: "Snow showers: Slight intensity",
        86: "Snow showers: Heavy intensity",
        95: "Thunderstorm: Slight or moderate",
        96: "Thunderstorm with slight hail",
        99: "Thunderstorm with heavy hail",
    }
    return weather_codes.get(code, "Unknown")

def main():
    console = Console()

    console.print(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    table = Table(title="Top 5 US and Global Cities and Their Current Weather")
    table.add_column("City", justify="right", style="cyan", no_wrap=True)
    table.add_column("Temperature (°C)", style="magenta")
    table.add_column("Temperature (°F)", style="green")
    table.add_column("Forecast", style="yellow")

    us_cities = {
        "New York": (40.71, -74.01),
        "Los Angeles": (34.05, -118.24),
        "Chicago": (41.88, -87.63),
        "Houston": (29.76, -95.37),
        "Phoenix": (33.45, -112.07),
    }

    global_cities = {
        "Tokyo": (35.6895, 139.6917),
        "Delhi": (28.7041, 77.1025),
        "Shanghai": (31.2304, 121.4737),
        "Dhaka": (23.8103, 90.4125),
        "Cairo": (30.0444, 31.2357),
    }

    table.add_row("[bold]Top 5 US Cities[/bold]", "", "", "")
    for city, (lat, lon) in us_cities.items():
        temp_c, weather_code = get_weather(lat, lon)
        temp_f = temp_c * 9/5 + 32
        forecast = weather_code_to_description(weather_code)
        table.add_row(city, f"{temp_c:.1f}", f"{temp_f:.1f}", forecast)

    table.add_row("[bold]Top 5 Global Cities[/bold]", "", "", "")
    for city, (lat, lon) in global_cities.items():
        temp_c, weather_code = get_weather(lat, lon)
        temp_f = temp_c * 9/5 + 32
        forecast = weather_code_to_description(weather_code)
        table.add_row(city, f"{temp_c:.1f}", f"{temp_f:.1f}", forecast)

    console.print(table)

if __name__ == "__main__":
    main()