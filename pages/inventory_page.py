from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class InventoryPage(BasePage):
    CONTAINER = (By.ID, "inventory_container")
    ITEM_NAMES = (By.CSS_SELECTOR, ".inventory_item_name")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")
    CART_LINK = (By.CSS_SELECTOR, ".shopping_cart_link")

    def is_loaded(self):
        return self.is_visible(self.CONTAINER, timeout=2)

    def item_names(self):
        return [el.text for el in self.find_all(self.ITEM_NAMES)]

    def _button_for(self, item_name):
        # The Add/Remove button inside the card whose title matches item_name
        return (
            By.XPATH,
            "//div[contains(@class,'inventory_item_description')]"
            f"[.//div[contains(@class,'inventory_item_name') and normalize-space()=\"{item_name}\"]]"
            "//button",
        )

    def is_in_cart(self, item_name):
        button = self.find(self._button_for(item_name))
        return button.text.strip().lower() == "remove"

    def add_to_cart(self, item_name):
        if not self.is_in_cart(item_name):
            self.click(self._button_for(item_name))

    def remove_from_cart(self, item_name):
        if self.is_in_cart(item_name):
            self.click(self._button_for(item_name))

    def cart_count(self):
        if not self.is_visible(self.CART_BADGE, timeout=1):
            return 0
        return int(self.text_of(self.CART_BADGE))

    def open_cart(self):
        self.click(self.CART_LINK)