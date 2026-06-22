from selenium.webdriver.support.ui import Select
from ui.pages.base_page import BasePage
from ui.locators.inventory_page_locators import InventoryPageLocators


class InventoryPage(BasePage):
    URL = "https://www.saucedemo.com/inventory.html"

    def add_item_to_cart(self, item_name=None):
        if item_name:
            pass
        self.click(InventoryPageLocators.ADD_TO_CART_BUTTON)

    def remove_item_from_cart(self):
        self.click(InventoryPageLocators.REMOVE_BUTTON)

    def get_cart_count(self):
        if self.is_element_present(InventoryPageLocators.CART_BADGE):
            return int(self.get_text(InventoryPageLocators.CART_BADGE))
        return 0

    def go_to_cart(self):
        self.click(InventoryPageLocators.CART_ICON)

    def sort_by_price_low_to_high(self):
        dropdown = self.find_element(InventoryPageLocators.SORT_DROPDOWN)
        select = Select(dropdown)
        select.select_by_value("lohi")

    def get_item_prices(self):
        price_elements = self.find_elements(InventoryPageLocators.ITEM_PRICES)
        prices = []
        for el in price_elements:
            text = el.text.replace("$", "")
            prices.append(float(text))
        return prices

    def logout(self):
        self.click(InventoryPageLocators.BURGER_MENU)
        self.wait.until(lambda d: self.is_element_present(InventoryPageLocators.LOGOUT_BUTTON))
        self.click(InventoryPageLocators.LOGOUT_BUTTON)