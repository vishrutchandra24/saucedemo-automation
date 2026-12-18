from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    CART_LIST = (By.CSS_SELECTOR, ".cart_list")
    ITEM_NAMES = (By.CSS_SELECTOR, ".cart_item .inventory_item_name")

    def item_names(self):
        self.find(self.CART_LIST)
        if not self.is_visible(self.ITEM_NAMES, timeout=2):
            return []
        return [el.text for el in self.driver.find_elements(*self.ITEM_NAMES)]
