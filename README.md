# SauceDemo Test Automation

UI test suite for [saucedemo.com](https://www.saucedemo.com/) built with **Python, pytest and Selenium 4**.

## What it shows
- **Page Object Model**: one class per page in `pages/`, sharing explicit-wait helpers from `BasePage`
- **Data-driven tests**: login cases live in `data/login_cases.csv` and cart cases in `data/cart_cases.json`
- **Pluggable data loader**: `utils/data_loader.py` reads CSV, JSON or Excel (.xlsx) based on the file extension. A `run` column (Y/N) switches individual cases on or off without touching code.
- **CI**: GitHub Actions runs the whole suite on every push and saves an HTML report as a build artifact

## Project layout
```
pages/        page objects (BasePage, LoginPage, InventoryPage, CartPage)
tests/        test files
data/         test data (CSV / JSON)
utils/        data loader
conftest.py   browser setup and the --headed option
```

## Run it locally
Requires Python 3.10+ and Google Chrome.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt

pytest                 # headless
pytest --headed        # watch the browser
pytest -m smoke        # quick smoke checks only
pytest --html=report.html --self-contained-html   # with an HTML report
```

Selenium Manager downloads the matching ChromeDriver automatically.

## Adding a test case
Add a row to `data/login_cases.csv` or an object to `data/cart_cases.json`. Each case gets its own named test in the pytest output, and no code changes are needed.
