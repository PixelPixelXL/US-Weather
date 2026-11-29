"""Fetch active alerts from the official NWS API."""
from __future__ import annotations

import requests

NWS_ALERTS_URL = "https://api.weather.gov/alerts/active"
HEADERS = {
    "User-Agent": "US-Weather-Monitor/0.1 (community weather dashboard)",
    "Accept": "application/geo+json",
}


def fetch_active_alerts(state: str | None = None) -> tuple[list[dict], str | None]:
    """Return active NWS alerts and an optional user-facing error."""
    params = {"status": " actual"}  # overwritten below to keep query explicit
    params = {"status": "actual"}
    if state:
        if len(state) != 2 or not state.isalpha():
            return [], "Use a valid two-letter US state or territory code."
        params["area"] = state
    try:
        response = requests.get(NWS_ALERTS_URL, params=params, headers=HEADERS, timeout=25)
        response.raise_for_status()
        payload = response.json()
        return payload.get("features", []), None
    except requests.RequestException as exc:
        return [], f"Could not reach the NWS API: {exc}"
    except ValueError:
        return [], "The NWS API returned an unreadable response."
