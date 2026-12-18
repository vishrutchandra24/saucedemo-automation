import pytest

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.data_loader import as_params


@pytest.fixture
def inventory(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    page = InventoryPage(driver)
    assert page.is_loaded()
    return page


@pytest.mark.parametrize("case", as_params("cart_cases.json"))
def test_add_items_to_cart(driver, inventory, case):
    for item in case["items"]:
        inventory.add_to_cart(item)

    assert inventory.cart_count() == len(case["items"])

    inventory.open_cart()
    assert sorted(CartPage(driver).item_names()) == sorted(case["items"])


@pytest.mark.smoke
def test_cart_starts_empty(inventory):
    assert inventory.cart_count() == 0

def test_add_any_item(inventory):
    first_item = inventory.item_names()[0]   # whatever product is listed first
    inventory.add_to_cart(first_item)
    assert inventory.cart_count() >= 1

def test_remove_item_from_cart(inventory):
    item = inventory.item_names()[0]      # first product on the page

    inventory.add_to_cart(item)
    assert inventory.cart_count() == 1    # added

    inventory.remove_from_cart(item)
    assert inventory.cart_count() == 0    # removed

@pytest.mark.parametrize("case", as_params("removed_cases.json"))
def test_remove_multiple_item_from_cart(driver, inventory, case):
    for item in case["items"]:
        inventory.add_to_cart(item)

    for item in case["remove"]:
        inventory.remove_from_cart(item)

    expected = [i for i in case["items"] if i not in case["remove"]]
    assert inventory.cart_count() == len(expected)

    inventory.open_cart()
    assert sorted(CartPage(driver).item_names()) == sorted(expected)

def test_add_same_items_again(inventory):
    items = inventory.item_names()[:3]        # first 3 products

    for item in items:                        # first round of adding
        inventory.add_to_cart(item)
    assert inventory.cart_count() == 3

    for item in items:                        # add the SAME items again
        inventory.add_to_cart(item)
    assert inventory.cart_count() == 3, "Adding again should not change the count"

    for item in items:
        assert inventory.is_in_cart(item), f"{item} fell out of the cart"
