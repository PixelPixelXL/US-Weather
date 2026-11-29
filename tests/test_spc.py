from src.outlooks.spc import OUTLOOK_PAGES


def test_spc_products_are_available():
    assert "Day 1 Convective Outlook" in OUTLOOK_PAGES
    assert "Day 2 Convective Outlook" in OUTLOOK_PAGES
    assert "Day 3 Convective Outlook" in OUTLOOK_PAGES
    assert "Fire Weather Outlook — Day 1" in OUTLOOK_PAGES
    assert "Mesoscale Discussions" in OUTLOOK_PAGES
    assert all(url.startswith("https://www.spc.noaa.gov/") for url in OUTLOOK_PAGES.values())
