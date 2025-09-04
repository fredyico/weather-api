# Weather API (FastAPI)

Tiny FastAPI service that wraps OpenWeather endpoints:
- `GET /weather?city=...&units=metric|imperial`
- `GET /forecast?city=...&hours=24&units=metric|imperial`

**Skills shown:** FastAPI, REST design, environment config, API integration, error handling.

## Quick start
```bash
pip install -r requirements.txt
cp .env.example .env  # add your OPENWEATHER_API_KEY
uvicorn app:app --reload --port 8000
# open http://127.0.0.1:8000/docs
```
## Endpoints

### GET /health
Check service status.

### GET /weather
Params: `city` (str), `units` (`metric|imperial`)
```bash
curl "http://127.0.0.1:8000/weather?city=Miramichi&units=metric"
```

### GET /forecast
Params: city (str), hours (3–120, multiple of 3), units
```bash
curl "http://127.0.0.1:8000/forecast?city=Halifax&hours=24&units=imperial"
```


```md
Create `.env` from `.env.example` and set `OPENWEATHER_API_KEY`. Do **not** commit `.env` with your own key. 
