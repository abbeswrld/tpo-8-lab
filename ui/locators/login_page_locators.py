from selenium.webdriver.common.by import By


class LoginPageLocators:
    USERNAME_INPUT = (By.CSS_SELECTOR, "input[data-test='username']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[data-test='password']")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "input[data-test='login-button']")
    ERROR_MESSAGE = (By.XPATH, "//h3[@data-test='error']")