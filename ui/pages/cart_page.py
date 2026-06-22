from ui.pages.base_page import BasePage
from ui.locators.cart_page_locators import CartPageLocators


class CartPage(BasePage):
    URL = "https://www.saucedemo.com/cart.html"

    def proceed_to_checkout(self):
        self.click(CartPageLocators.CHECKOUT_BUTTON)

    def get_cart_items_count(self):
        return len(self.find_elements(CartPageLocators.CART_ITEM))