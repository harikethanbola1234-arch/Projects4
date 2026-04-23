# Weather App (Terminal)

Fetches current weather using OpenWeatherMap API. Configure your API key in `.env`.
Includes simple caching to reduce API calls.

## Setup
```bash
pip install -r requirements.txt
echo "OWM_API_KEY=YOUR_KEY_HERE" > .env
```

## Run
```bash
python app.py --city "Hyderabad" --units metric
```
