# Telecom Dashboard (scaffold)

This workspace contains a Streamlit-based Telecom Customer & Revenue Analytics dashboard scaffold. Run `streamlit run app.py` from the `telecom-dashboard` folder to start.

Screenshots
- To export a PNG screenshot automatically, install Playwright and run the helper:

```bash
python -m pip install -r requirements.txt
playwright install
python scripts/screenshot_playwright.py
```

Icons & Brand
- See `BRAND.md` and the SVGs under `assets/icons/` for the logo and icon set.

Key files

- [telecom-dashboard/data/synthetic_data_generator.py](telecom-dashboard/data/synthetic_data_generator.py) — deterministic synthetic data generator
- [telecom-dashboard/app.py](telecom-dashboard/app.py) — Streamlit entry
- [telecom-dashboard/services](telecom-dashboard/services) — business logic and KPI functions
- [telecom-dashboard/pages](telecom-dashboard/pages) — Streamlit pages
