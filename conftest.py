"""Shared pytest setup: browser options and the `driver` fixture."""
import time

import pytest
from selenium import webdriver

BASE_URL = "https://www.saucedemo.com/"


def pytest_addoption(parser):
    parser.addoption(
        "--headed",
        action="store_true",
        default=False,
        help="Show the browser window (default runs headless).",
    )
    parser.addoption(
        "--pause",
        type=float,
        default=3,
        help="Pause the browser window to allow time to look (default 0).",
    )


@pytest.fixture
def driver(request):
    options = webdriver.ChromeOptions()
    if not request.config.getoption("--headed"):
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1366,900")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    # Stop Chrome's "change your password" pop-up from blocking the tests
    # (SauceDemo's shared password shows up in leaked-password lists).
    options.add_argument("--disable-features=PasswordLeakDetection")
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )

    pause = request.config.getoption("--pause")

    # Selenium Manager (built into Selenium 4.6+) downloads the right
    # chromedriver automatically. No webdriver-manager needed.
    drv = webdriver.Chrome(options=options)
    drv.get(BASE_URL)
    time.sleep(pause)
    yield drv
    time.sleep(pause)
    drv.quit()
    
