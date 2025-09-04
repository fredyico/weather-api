# core_weather.py
import os
from typing import Dict, Any, List
from datetime import datetime
import requests

from dotenv import load_dotenv
load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")
BASE = "http://api.openweathermap.org/data/2.5"

def _to_local(t: int, tz: int) -> str:
    return datetime.utcfromtimestamp(t + tz).strftime("%Y-%m-%d %H:%M")

def get_current_weather(city: str, units: str = "metric") -> Dict[str, Any]:
    if not API_KEY:
        raise RuntimeError("OPENWEATHER_API_KEY not set")
    url = f"{BASE}/weather?q={city}&appid={API_KEY}&units={units}"
    r = requests.get(url, timeout=10)
    data = r.json()
    cod = int(data.get("cod", 0))
    if cod != 200:
        raise ValueError(data.get("message", "error"))
    tz = data["timezone"]
    return {
        "city": data["name"],
        "description": data["weather"][0]["description"],
        "temp": round(data["main"]["temp"]),
        "feels": round(data["main"]["feels_like"]),
        "humidity": data["main"]["humidity"],
        "pressure": data["main"]["pressure"],
        "wind_speed": round(float(data["wind"]["speed"]), 1),
        "cloud_pct": data["clouds"]["all"],
        "sunrise_local": _to_local(data["sys"]["sunrise"], tz),
        "sunset_local": _to_local(data["sys"]["sunset"], tz),
        "units": units,
    }

def get_forecast(city: str, hours: int = 24, units: str = "metric") -> Dict[str, Any]:
    if not API_KEY:
        raise RuntimeError("OPENWEATHER_API_KEY not set")
    url = f"{BASE}/forecast?q={city}&appid={API_KEY}&units={units}"
    r = requests.get(url, timeout=10)
    data = r.json()
    cod = int(data.get("cod", 0)) if isinstance(data.get("cod"), (int, str)) else 0
    if cod != 200:
        raise ValueError(data.get("message", "error"))
    tz = data["city"]["timezone"]
    steps = max(1, hours // 3)
    rows: List[Dict[str, Any]] = []
    for item in data["list"][:steps]:
        rows.append({
            "time_local": _to_local(int(item["dt"]), tz),
            "temp": round(item["main"]["temp"]),
            "feels": round(item["main"]["feels_like"]),
            "humidity": int(item["main"]["humidity"]),
        })
    return {"city": data["city"]["name"], "units": units, "points": rows}
