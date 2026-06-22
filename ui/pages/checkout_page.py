from ui.pages.base_page import BasePage
from ui.locators.checkout_page_locators import CheckoutPageLocators


class CheckoutPage(BasePage):
    URL = "https://www.saucedemo.com/checkout-step-one.html"

    def fill_checkout_form(self, first_name, last_name, zip_code):
        self.send_keys(CheckoutPageLocators.FIRST_NAME_INPUT, first_name)
        self.send_keys(CheckoutPageLocators.LAST_NAME_INPUT, last_name)
        self.send_keys(CheckoutPageLocators.ZIP_INPUT, zip_code)

    def continue_checkout(self):
        self.click(CheckoutPageLocators.CONTINUE_BUTTON)

    def finish_checkout(self):
        self.click(CheckoutPageLocators.FINISH_BUTTON)

    def get_complete_message(self):
        return self.get_text(CheckoutPageLocators.COMPLETE_HEADER)

    def is_checkout_complete(self):
        return self.is_element_present(CheckoutPageLocators.COMPLETE_HEADER)