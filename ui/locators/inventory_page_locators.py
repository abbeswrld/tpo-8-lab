from selenium.webdriver.common.by import By


class InventoryPageLocators:
    ITEM_NAME = (By.CSS_SELECTOR, "div[data-test='inventory-item-name']")
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, "button[data-test^='add-to-cart']")
    REMOVE_BUTTON = (By.CSS_SELECTOR, "button[data-test^='remove']")
    CART_BADGE = (By.CSS_SELECTOR, "span[data-test='shopping-cart-badge']")
    CART_ICON = (By.CSS_SELECTOR, "a[data-test='shopping-cart-link']")
    SORT_DROPDOWN = (By.XPATH, "//select[@data-test='product-sort-container']")
    ITEM_PRICES = (By.XPATH, "//div[@data-test='inventory-item-price']")
    BURGER_MENU = (By.XPATH, "//button[@id='react-burger-menu-btn']")
    LOGOUT_BUTTON = (By.XPATH, "//a[@id='logout_sidebar_link']")