"""Playwright-based screenshot helper.

Usage:
  pip install playwright
  playwright install
  python scripts/screenshot_playwright.py

This script expects a running Streamlit server at http://localhost:8501
"""
from playwright.sync_api import sync_playwright


def capture(url: str = "http://localhost:8501", out: str = "telecom_dashboard_screenshot.png"):
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1366, "height": 900})
        page.goto(url, wait_until="networkidle")
        page.wait_for_timeout(1500)
        page.screenshot(path=out, full_page=True)
        browser.close()
        print(f"Saved screenshot to {out}")


if __name__ == "__main__":
    capture()
