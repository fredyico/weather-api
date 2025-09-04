# app.py
from fastapi import FastAPI, Query
from fastapi.responses import JSONResponse
from typing import Literal
from core_weather import get_current_weather, get_forecast

app = FastAPI(title="Weather API (FastAPI)",
              version="0.1.0",
              description="Simple API wrapping OpenWeather current + forecast.")

Units = Literal["metric", "imperial"]

@app.get("/health")
def health():
    return {"ok": True}

@app.get("/weather")
def weather(city: str = Query(..., min_length=2),
            units: Units = "metric"):
    try:
        data = get_current_weather(city, units=units)
        return data
    except ValueError as e:
        return JSONResponse({"error": str(e)}, status_code=404)
    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=500)

@app.get("/forecast")
def forecast(city: str = Query(..., min_length=2),
             hours: int = Query(24, ge=3, le=120, multiple_of=3),
             units: Units = "metric"):
    try:
        data = get_forecast(city, hours=hours, units=units)
        return data
    except ValueError as e:
        return JSONResponse({"error": str(e)}, status_code=404)
    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=500)
