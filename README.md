# US Weather Monitor 🌩️

A lightweight Python web dashboard for monitoring official United States weather hazards.

## Features

- **NWS active alerts:** filter current alerts by state and search event/location text.
- **SPC outlooks:** Day 1–8 convective outlooks, severe-weather probabilities, fire-weather outlooks, mesoscale discussions and watch products.
- **NEXRAD radar:** NWS radar viewer with a full-screen link and embedded view.

## Run locally (Termux, Linux, macOS, Windows)

Python 3.10 or newer is recommended.

```bash
git clone https://github.com/PixelPixelXL/US-Weather.git
cd US-Weather
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in your browser.

On Android/Termux, keep the Termux session running while using the local web app.

## Data sources

- [National Weather Service API](https://www.weather.gov/documentation/services-web-api)
- [Storm Prediction Center](https://www.spc.noaa.gov/)
- [NWS Radar](https://radar.weather.gov/)

This dashboard displays official source products. It does not issue warnings or replace instructions from local emergency authorities. API and embedded-page availability depends on upstream services.

## Deployment

The app is a Flask server. It can be deployed to a Python-compatible host using the start command `python app.py` (configure the host's required port/bind address if deploying externally).

## License

MIT
