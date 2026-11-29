"""US Weather Monitor — lightweight Flask dashboard."""
from __future__ import annotations

from flask import Flask, render_template_string, request
from src.alerts.nws_alerts import fetch_active_alerts
from src.outlooks.spc import OUTLOOK_PAGES
from src.radar.nexrad import RADAR_URL

app = Flask(__name__)

PAGE = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>US Weather Monitor</title>
  <style>
    :root { color-scheme: dark; --bg:#091522; --panel:#122438; --muted:#a9bdce; --accent:#55c4e8; }
    * { box-sizing:border-box; }
    body { margin:0; font:16px/1.5 system-ui,sans-serif; background:var(--bg); color:#eef6fc; }
    header { padding:26px max(20px,calc((100% - 1100px)/2)); background:linear-gradient(120deg,#10243b,#174b69); }
    h1 { margin:0; font-size:clamp(1.6rem,4vw,2.3rem); }
    header p { margin:6px 0 0; color:#d5e8f5; }
    nav { display:flex; flex-wrap:wrap; gap:10px; padding:14px 20px; background:#0d1d2d; border-bottom:1px solid #263c50; }
    nav a,.button { color:#06131d; background:var(--accent); padding:9px 13px; border-radius:8px; text-decoration:none; font-weight:650; }
    nav a.active { outline:2px solid white; }
    main { max-width:1100px; margin:24px auto; padding:0 18px 40px; }
    .panel,.alert { background:var(--panel); border:1px solid #263c50; border-radius:12px; padding:17px; margin:14px 0; }
    .muted,small { color:var(--muted); }
    input { background:#091522; color:white; border:1px solid #466078; border-radius:7px; padding:10px; min-width:0; }
    form { display:flex; flex-wrap:wrap; gap:10px; align-items:end; }
    label { display:grid; gap:5px; color:var(--muted); }
    .alert h3 { margin:0 0 6px; }
    .alert p { white-space:pre-wrap; }
    iframe { width:100%; min-height:70vh; border:1px solid #263c50; border-radius:10px; background:white; }
    a { color:#75d6f4; } .button { display:inline-block; color:#06131d; margin:6px 6px 6px 0; }
    @media(max-width:600px) { form label { width:100%; } input { width:100%; } }
  </style>
</head>
<body>
<header><h1>🌩️ US Weather Monitor</h1><p>United States · Official NWS alerts · SPC outlooks · NEXRAD radar</p></header>
<nav>
  <a class="{{ 'active' if page == 'Overview' else '' }}" href="/">Overview</a>
  <a class="{{ 'active' if page == 'NWS Alerts' else '' }}" href="/alerts">NWS Alerts</a>
  <a class="{{ 'active' if page == 'SPC Outlooks' else '' }}" href="/outlooks">SPC Outlooks</a>
  <a class="{{ 'active' if page == 'NEXRAD Radar' else '' }}" href="/radar">NEXRAD Radar</a>
</nav>
<main>
{% if page in ['Overview', 'NWS Alerts'] %}
  <h2>Active National Weather Service alerts</h2>
  <form method="get" action="/alerts" class="panel">
    <label>State code (optional)<input name="state" value="{{ state }}" maxlength="2" placeholder="OK, TX, FL"></label>
    <label>Search event or location<input name="q" value="{{ q }}" placeholder="Tornado Warning, county…"></label>
    <button class="button" type="submit">Filter alerts</button>
  </form>
  {% if error %}<div class="panel">⚠️ {{ error }}</div>
  {% else %}
    <p class="muted">{{ alerts|length }} active alert(s) returned{% if q %}, filtered by “{{ q }}”{% endif %}.</p>
    {% for a in alerts %}
      <article class="alert">
        <h3>{{ a.get('event','Weather alert') }} · {{ a.get('severity','Unknown') }}</h3>
        <p>{{ a.get('headline') or a.get('areaDesc','Details unavailable') }}</p>
        <small>Area: {{ a.get('areaDesc','Not specified') }} · Expires: {{ a.get('expires','Not specified') }}</small>
        {% if a.get('description') %}<details><summary>Full description</summary><p>{{ a.get('description') }}</p></details>{% endif %}
        {% if a.get('instruction') %}<details><summary>Instructions</summary><p>{{ a.get('instruction') }}</p></details>{% endif %}
        {% if a.get('web') %}<p><a href="{{ a.get('web') }}" target="_blank" rel="noopener">Open official NWS alert ↗</a></p>{% endif %}
      </article>
    {% else %}<div class="panel">No alerts match these filters.</div>{% endfor %}
  {% endif %}
  {% if page == 'Overview' %}
    <section class="panel"><h2>Quick access</h2>
      <a class="button" href="https://www.spc.noaa.gov/products/outlook/">SPC Convective Outlooks</a>
      <a class="button" href="https://www.spc.noaa.gov/products/watch/">SPC Watches</a>
      <a class="button" href="{{ radar_url }}">NWS Radar</a>
    </section>
  {% endif %}
{% elif page == 'SPC Outlooks' %}
  <h2>Storm Prediction Center (SPC)</h2>
  <p class="muted">Official convective, probabilistic, fire-weather and mesoscale products.</p>
  {% for name, url in outlooks.items() %}
    <section class="panel"><strong>{{ name }}</strong><p><a href="{{ url }}" target="_blank" rel="noopener">Open official SPC product ↗</a></p></section>
  {% endfor %}
{% elif page == 'NEXRAD Radar' %}
  <h2>NWS Radar — United States</h2>
  <p><a class="button" href="{{ radar_url }}" target="_blank" rel="noopener">Open full-screen NWS radar ↗</a></p>
  <iframe src="{{ radar_url }}" title="National Weather Service radar" loading="lazy"></iframe>
  <p class="muted">If the embedded viewer does not load, use the full-screen link.</p>
{% endif %}
<p class="muted">Sources: NOAA / National Weather Service and Storm Prediction Center. Refresh the page for updated data.</p>
</main></body></html>
"""

def render_page(page: str, state: str = "", q: str = ""):
    alerts, error = fetch_active_alerts(state=state.strip().upper() or None) if page in ("Overview", "NWS Alerts") else ([], None)
    if q and not error:
        needle = q.lower()
        alerts = [a.get("properties", a) for a in alerts]
        alerts = [a for a in alerts if needle in " ".join(
            str(a.get(k, "")) for k in ("event", "areaDesc", "headline", "description")
        ).lower()]
    else:
        alerts = [a.get("properties", a) for a in alerts]
    return render_template_string(
        PAGE, page=page, alerts=alerts, error=error, state=state, q=q,
        outlooks=OUTLOOK_PAGES, radar_url=RADAR_URL
    )

@app.get("/")
def overview():
    return render_page("Overview")

@app.get("/alerts")
def alert_page():
    return render_page("NWS Alerts", request.args.get("state", ""), request.args.get("q", ""))

@app.get("/outlooks")
def outlook_page():
    return render_page("SPC Outlooks")

@app.get("/radar")
def radar_page():
    return render_page("NEXRAD Radar")

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
