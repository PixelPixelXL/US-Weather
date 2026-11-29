"""US Weather Monitor — Streamlit dashboard for US weather hazards."""
from __future__ import annotations

import streamlit as st
import streamlit.components.v1 as components

from src.alerts.nws_alerts import fetch_active_alerts
from src.outlooks.spc import OUTLOOK_PAGES
from src.radar.nexrad import RADAR_URL

st.set_page_config(page_title="US Weather Monitor", page_icon="🌩️", layout="wide")

st.markdown("""
<style>
  .block-container {padding-top: 1.5rem; max-width: 1500px;}
  .hero {padding: 1.2rem 1.4rem; border-radius: 14px;
         background: linear-gradient(120deg,#10243b,#174b69); color: white; margin-bottom: 1rem;}
  .hero h1 {margin:0; color:white;} .hero p {margin:.35rem 0 0; color:#d5e8f5;}
  [data-testid="stMetric"] {background:rgba(128,128,128,.08); padding:12px; border-radius:10px;}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="hero"><h1>🌩️ US Weather Monitor</h1><p>United States · Official NWS alerts · SPC outlooks · NEXRAD radar</p></div>', unsafe_allow_html=True)

with st.sidebar:
    st.title("Navigation")
    page = st.radio("Sections", ["Overview", "NWS Alerts", "SPC Outlooks", "NEXRAD Radar"])
    st.divider()
    st.caption("Data from NOAA / National Weather Service and Storm Prediction Center.")
    st.caption("Refresh the page to retrieve the latest products.")

if page in ("Overview", "NWS Alerts"):
    st.subheader("Active National Weather Service alerts")
    col1, col2 = st.columns([1, 2])
    with col1:
        state = st.text_input("Filter by state (2-letter code)", placeholder="e.g. OK, TX, FL").strip().upper()
    with col2:
        search = st.text_input("Search alert type or location", placeholder="Tornado Warning, county, city…").strip().lower()
    with st.spinner("Retrieving active NWS alerts…"):
        alerts, error = fetch_active_alerts(state=state or None)
    if error:
        st.error(error)
    else:
        st.metric("Active alerts returned", len(alerts))
        if search:
            alerts = [a for a in alerts if search in " ".join([
                a.get("event", ""), a.get("areaDesc", ""), a.get("headline", ""), a.get("description", "")
            ]).lower()]
        if not alerts:
            st.info("No alerts match these filters.")
        for alert in alerts:
            props = alert.get("properties", alert)
            event = props.get("event", "Weather alert")
            severity = props.get("severity", "Unknown")
            headline = props.get("headline") or props.get("areaDesc", "Details unavailable")
            with st.expander(f"{event} · {severity} — {headline[:120]}"):
                st.write("**Area:**", props.get("areaDesc", "Not specified"))
                st.write("**Issued:**", props.get("sent", "Not specified"))
                st.write("**Effective:**", props.get("effective", "Not specified"))
                st.write("**Expires:**", props.get("expires", "Not specified"))
                if props.get("instruction"):
                    st.info(props["instruction"])
                if props.get("description"):
                    st.write(props["description"])
                if props.get("web"):
                    st.link_button("Open official NWS alert", props["web"])
    if page == "Overview":
        st.divider()
        st.subheader("Quick access")
        a, b, c = st.columns(3)
        a.link_button("SPC Convective Outlooks", "https://www.spc.noaa.gov/products/outlook/")
        b.link_button("SPC Watches", "https://www.spc.noaa.gov/products/watch/")
        c.link_button("NWS Radar", RADAR_URL)

elif page == "SPC Outlooks":
    st.subheader("Storm Prediction Center (SPC)")
    st.write("Official convective, probabilistic, fire-weather and mesoscale products.")
    product = st.selectbox("Product", list(OUTLOOK_PAGES))
    url = OUTLOOK_PAGES[product]
    st.link_button("Open this product at the SPC", url)
    components.iframe(url, height=760, scrolling=True)
    st.caption("SPC products may be updated during the day. The official page is the source of record.")

elif page == "NEXRAD Radar":
    st.subheader("NWS Radar — United States")
    st.write("Interactive radar viewer from the National Weather Service.")
    st.link_button("Open full-screen NWS radar", RADAR_URL)
    components.iframe(RADAR_URL, height=780, scrolling=True)
    st.caption("Radar availability and refresh intervals depend on the NWS radar network.")
