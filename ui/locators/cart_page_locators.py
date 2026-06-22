from selenium.webdriver.common.by import By


class CartPageLocators:
    CHECKOUT_BUTTON = (By.CSS_SELECTOR, "button[data-test='checkout']")
    CART_ITEM = (By.XPATH, "//div[@data-test='inventory-item']")