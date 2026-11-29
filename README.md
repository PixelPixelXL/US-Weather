# US Weather Monitor 🌩️

A Python web dashboard for monitoring official United States weather hazards.

## Features

- **NWS active alerts:** filter current alerts by state and search event/location text.
- **SPC outlooks:** Day 1–8 convective outlooks, severe-weather probabilities, fire-weather outlooks, mesoscale discussions and watch products.
- **NEXRAD radar:** embedded National Weather Service radar viewer with a full-screen link.

## Run locally

Python 3.10 or newer is recommended.

```bash
git clone https://github.com/PixelPixelXL/US-Weather.git
cd US-Weather
python -m venv .venv
# Linux / macOS:
source .venv/bin/activate
# Windows PowerShell:
# .venv\\Scripts\\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

Open the local URL printed by Streamlit (usually http://localhost:8501).

## Data sources

- [National Weather Service API](https://www.weather.gov/documentation/services-web-api)
- [Storm Prediction Center](https://www.spc.noaa.gov/)
- [NWS Radar](https://radar.weather.gov/)

This dashboard displays official source products. It does not issue warnings or replace instructions from local emergency authorities. API and embedded-page availability depends on upstream services.

## Deployment

Deploy on [Streamlit Community Cloud](https://share.streamlit.io/) by selecting this repository and setting the main file to `app.py`.

## License

MIT
