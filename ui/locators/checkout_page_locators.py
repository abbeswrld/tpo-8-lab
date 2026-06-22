from selenium.webdriver.common.by import By


class CheckoutPageLocators:
    FIRST_NAME_INPUT = (By.CSS_SELECTOR, "input[data-test='firstName']")
    LAST_NAME_INPUT = (By.CSS_SELECTOR, "input[data-test='lastName']")
    ZIP_INPUT = (By.CSS_SELECTOR, "input[data-test='postalCode']")
    CONTINUE_BUTTON = (By.CSS_SELECTOR, "input[data-test='continue']")
    FINISH_BUTTON = (By.CSS_SELECTOR, "button[data-test='finish']")
    COMPLETE_HEADER = (By.XPATH, "//h2[@data-test='complete-header']")
    TOTAL_LABEL = (By.XPATH, "//div[@data-test='total-info-label']")