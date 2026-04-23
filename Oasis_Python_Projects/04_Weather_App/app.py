import argparse
import os
import time
from pathlib import Path
import requests
from dotenv import load_dotenv
import json


load_dotenv()

API = "https://api.openweathermap.org/data/2.5/weather"
CACHE = Path(".cache_weather.json")

def cached_get(url, params, ttl=300):
    key = json.dumps({"u": url, "p": params}, sort_keys=True)
    now = time.time()
    data = {}
    if CACHE.exists():
        try:
            data = json.loads(CACHE.read_text())
        except Exception:
            data = {}
    rec = data.get(key)
    if rec and now - rec["time"] < ttl:
        return rec["payload"]
    resp = requests.get(url, params=params, timeout=10)
    resp.raise_for_status()
    payload = resp.json()
    data[key] = {"time": now, "payload": payload}
    CACHE.write_text(json.dumps(data))
    return payload

def main():
    parser = argparse.ArgumentParser(description="Weather App (OpenWeatherMap)")
    parser.add_argument("--city", required=True)
    parser.add_argument("--units", choices=["metric", "imperial"], default="metric")
    args = parser.parse_args()

    api_key = os.getenv("OWM_API_KEY")
    if not api_key:
        raise SystemExit("Set OWM_API_KEY in .env")

    params = {"q": args.city, "units": args.units, "appid": api_key}
    data = cached_get(API, params)
    name = data.get("name", args.city)
    main = data["main"]
    weather = data["weather"][0]["description"]
    temp = main["temp"]
    feels = main["feels_like"]
    hum = main["humidity"]
    wind = data.get("wind", {}).get("speed", 0)

    print(f"{name}: {weather}")
    print(f"Temp: {temp}°, feels like {feels}°")
    print(f"Humidity: {hum}% | Wind: {wind} m/s")

if __name__ == "__main__":
    main()
