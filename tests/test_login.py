import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.data_loader import as_params


@pytest.mark.parametrize("case", as_params("login_cases.csv"))
def test_login(driver, case):
    login = LoginPage(driver)
    login.login(case["username"], case["password"])

    if str(case["should_pass"]).lower() == "true":
        assert InventoryPage(driver).is_loaded(), "Inventory page did not load"
        assert "inventory.html" in login.url
    else:
        assert login.has_error(), "Expected an error message, got none"
        assert case["expected_error"] in login.error_message()


@pytest.mark.smoke
def test_inventory_shows_six_products(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    assert len(InventoryPage(driver).item_names()) == 6
