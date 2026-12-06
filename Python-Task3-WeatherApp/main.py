
import requests

def get_weather(city):
    try:
        # Find city coordinates
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"
        geo_params = {"name": city, "count": 1}

        geo_response = requests.get(
            geo_url, params=geo_params, timeout=10
        )
        geo_response.raise_for_status()
        locations = geo_response.json().get("results", [])

        if not locations:
            print("City not found. Try another city.")
            return

        place = locations[0]
        latitude = place["latitude"]
        longitude = place["longitude"]

        # Get current weather
        weather_url = "https://api.open-meteo.com/v1/forecast"
        weather_params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": [
                "temperature_2m",
                "relative_humidity_2m",
                "apparent_temperature",
                "wind_speed_10m",
                "weather_code"
            ]
        }

        response = requests.get(
            weather_url, params=weather_params, timeout=10
        )
        response.raise_for_status()
        current = response.json()["current"]

        print("\n========== WEATHER REPORT ==========")
        print("City:", place["name"])
        print("Country:", place.get("country", "Unknown"))
        print("Temperature:", current["temperature_2m"], "°C")
        print("Feels like:", current["apparent_temperature"], "°C")
        print("Humidity:", current["relative_humidity_2m"], "%")
        print("Wind speed:", current["wind_speed_10m"], "km/h")
        print("Weather code:", current["weather_code"])
        print("====================================")

    except requests.exceptions.RequestException as error:
        print("Connection error:", error)


def main():
    print("===== VINAY WEATHER APP =====")
    city = input("Enter city name: ").strip()

    if city:
        get_weather(city)
    else:
        print("Please enter a city name.")


if __name__ == "__main__":
    main()
