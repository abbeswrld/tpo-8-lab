from ui.pages.base_page import BasePage
from ui.locators.login_page_locators import LoginPageLocators


class LoginPage(BasePage):
    URL = "https://www.saucedemo.com/"

    def open(self):
        super().open(self.URL)

    def login(self, username, password):
        self.send_keys(LoginPageLocators.USERNAME_INPUT, username)
        self.send_keys(LoginPageLocators.PASSWORD_INPUT, password)
        self.click(LoginPageLocators.LOGIN_BUTTON)

    def get_error_message(self):
        return self.get_text(LoginPageLocators.ERROR_MESSAGE)

    def is_error_displayed(self):
        return self.is_element_present(LoginPageLocators.ERROR_MESSAGE)