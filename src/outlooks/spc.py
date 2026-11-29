"""Official Storm Prediction Center product pages."""
SPC_ROOT = "https://www.spc.noaa.gov/products"

OUTLOOK_PAGES = {
    "Day 1 Convective Outlook": f"{SPC_ROOT}/outlook/day1otlk.html",
    "Day 2 Convective Outlook": f"{SPC_ROOT}/outlook/day2otlk.html",
    "Day 3 Convective Outlook": f"{SPC_ROOT}/outlook/day3otlk.html",
    "Day 4–8 Convective Outlook": f"{SPC_ROOT}/exper/day4-8/",
    "Day 1 Tornado / Wind / Hail Probabilities": f"{SPC_ROOT}/outlook/",
    "Fire Weather Outlook — Day 1": f"{SPC_ROOT}/fire_wx/fwdy1.html",
    "Fire Weather Outlook — Day 2": f"{SPC_ROOT}/fire_wx/fwdy2.html",
    "Mesoscale Discussions": f"{SPC_ROOT}/md/",
    "Tornado and Severe Thunderstorm Watches": f"{SPC_ROOT}/watch/",
}
