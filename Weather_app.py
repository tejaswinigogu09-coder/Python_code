import requests


def get_weather(lat, lon):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()  # raises an error for a bad response
        current = response.json()["current"]

        print("Current Weather Details")
        print(f"Temperature: {current['temperature_2m']} °C")
        print(f"Humidity: {current['relative_humidity_2m']} %")
        print(f"Wind Speed: {current['wind_speed_10m']} km/h")

    except requests.exceptions.RequestException as e:
        print("Could not get the weather. Check your internet or the values entered.")
        print("Error:", e)


try:
    latitude = float(input("Enter latitude: "))
    longitude = float(input("Enter longitude: "))
    get_weather(latitude, longitude)
except ValueError:
    print("Invalid input. Please enter numbers only.")
