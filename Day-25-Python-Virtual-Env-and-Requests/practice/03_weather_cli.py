import argparse
import requests

URL = "https://api.open-meteo.com/v1/forecast"

parser = argparse.ArgumentParser(description="Current weather by coordinates")
parser.add_argument("--lat", type=float, required=True, help="Latitude (-90 to 90)")
parser.add_argument("--lon", type=float, required=True, help="Longitude (-180 to 180)")
args = parser.parse_args()

if not -90 <= args.lat <= 90 or not -180 <= args.lon <= 180:
    parser.error("Invalid coordinates")

params = {
    "latitude": args.lat,
    "longitude": args.lon,
    "current_weather": "true",
}

try:
    response = requests.get(URL, params=params, timeout=10)
    response.raise_for_status()
    weather = response.json()["current_weather"]
except requests.exceptions.RequestException as e:
    print("Could not fetch weather:", e)
except KeyError:
    print("Unexpected response format.")
else:
    print(f"Temperature : {weather['temperature']} °C")
    print(f"Wind speed  : {weather['windspeed']} km/h")
    print(f"Time        : {weather['time']}")