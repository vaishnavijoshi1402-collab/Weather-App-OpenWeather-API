import os
import requests
from dotenv import load_dotenv
from datetime import datetime

# Load API key
load_dotenv()

print("API key loaded:", bool(os.getenv("OPENWEATHER_KEY")))
print("API key length:", len(os.getenv("OPENWEATHER_KEY", "")))

API_KEY = os.getenv("OPENWEATHER_KEY")

WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"


# Get current weather
def get_weather(city):

    if not API_KEY:
        print("API key not found. Check your .env file.")
        return None

    try:
        response = requests.get(
            WEATHER_URL,
            params={
                "q": city,
                "appid": API_KEY,
                "units": "metric"
            },
            timeout=10
        )

        if response.status_code == 404:
            print("City not found! Please enter a valid city.")
            return None

        if response.status_code == 401:
            print("Invalid API key or key not activated yet.")
            return None

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as e:
        print("Network error:", e)
        return None


# Display current weather
def display_weather(data):

    print("\n========== CURRENT WEATHER ==========")

    print("City:", data.get("name"))

    main = data.get("main", {})
    weather = data.get("weather", [{}])[0]
    wind = data.get("wind", {})

    print("Temperature:", main.get("temp"), "°C")
    print("Feels Like:", main.get("feels_like"), "°C")
    print("Humidity:", main.get("humidity"), "%")
    print("Weather:", weather.get("description"))
    print("Wind Speed:", wind.get("speed"), "m/s")

    print("=====================================")


# Get 5-day forecast
def get_forecast(city):

    try:
        response = requests.get(
            FORECAST_URL,
            params={
                "q": city,
                "appid": API_KEY,
                "units": "metric"
            },
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as e:
        print("Forecast error:", e)
        return None


# Display forecast
def display_forecast(data):

    if not data:
        return

    print("\n========== 5 DAY FORECAST ==========")

    daily_data = {}

    for item in data.get("list", []):

        date = item["dt_txt"].split(" ")[0]

        if date not in daily_data:
            daily_data[date] = item

    for date, item in list(daily_data.items())[:5]:

        temp = item["main"]["temp"]
        description = item["weather"][0]["description"]

        print(
            date,
            "| Temperature:", temp, "°C",
            "| Weather:", description
        )

    print("====================================")


# Main program
def main():

    print("\nWELCOME TO WEATHER APP")

    while True:

        city = input(
            "\nEnter city name (press Enter to exit): "
        ).strip()

        if not city:
            print("Thank you for using Weather App!")
            break

        weather_data = get_weather(city)

        if weather_data:

            display_weather(weather_data)

            forecast_data = get_forecast(city)

            if forecast_data:
                display_forecast(forecast_data)


if __name__ == "__main__":
    main()