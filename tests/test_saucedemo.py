import allure
import pytest
from ui.pages.login_page import LoginPage
from ui.pages.inventory_page import InventoryPage
from ui.pages.cart_page import CartPage
from ui.pages.checkout_page import CheckoutPage
from ui.locators.inventory_page_locators import InventoryPageLocators
from ui.locators.checkout_page_locators import CheckoutPageLocators
from ui.locators.login_page_locators import LoginPageLocators


@allure.epic("SauceDemo Автотесты")
@allure.feature("Авторизация")
class TestLogin:

    @allure.story("Успешный вход")
    @allure.title("Тест №1: Вход с валидными данными")
    def test_valid_login(self, driver, login_page):
        login_page.open()
        login_page.login("standard_user", "secret_sauce")
        inventory_page = InventoryPage(driver)
        assert inventory_page.is_element_present(InventoryPageLocators.ITEM_NAME), "Страница каталога не загрузилась"

    @allure.story("Неуспешный вход")
    @allure.title("Тест №2: Вход с невалидным паролем")
    def test_invalid_password(self, driver, login_page):
        login_page.open()
        login_page.login("standard_user", "wrong_pass")
        assert login_page.is_error_displayed(), "Сообщение об ошибке не появилось"
        assert "Username and password do not match" in login_page.get_error_message()

    @allure.story("Неуспешный вход")
    @allure.title("Тест №3: Вход заблокированного пользователя")
    def test_locked_out_user(self, driver, login_page):
        login_page.open()
        login_page.login("locked_out_user", "secret_sauce")
        assert login_page.is_error_displayed(), "Сообщение об ошибке не появилось"
        assert "locked out" in login_page.get_error_message()


@allure.epic("SauceDemo Автотесты")
@allure.feature("Корзина")
class TestCart:

    @allure.story("Добавление/удаление")
    @allure.title("Тест №4: Добавление товара в корзину")
    def test_add_item_to_cart(self, driver, logged_in_page):
        logged_in_page.add_item_to_cart()
        assert logged_in_page.get_cart_count() == 1, "Товар не добавился в корзину"

    @allure.story("Добавление/удаление")
    @allure.title("Тест №5: Удаление товара из корзины")
    def test_remove_item_from_cart(self, driver, logged_in_page):
        logged_in_page.add_item_to_cart()
        logged_in_page.remove_item_from_cart()
        assert logged_in_page.get_cart_count() == 0, "Товар не удалился из корзины"

    @allure.story("Навигация")
    @allure.title("Тест №6: Переход в корзину")
    def test_go_to_cart(self, driver, logged_in_page):
        logged_in_page.add_item_to_cart()
        logged_in_page.go_to_cart()
        cart_page = CartPage(driver)
        assert cart_page.get_cart_items_count() == 1, "В корзине нет товаров"


@allure.epic("SauceDemo Автотесты")
@allure.feature("Оформление заказа")
class TestCheckout:

    @allure.story("Полный процесс")
    @allure.title("Тест №7: Оформление заказа (Checkout)")
    def test_checkout(self, driver, logged_in_page):
        logged_in_page.add_item_to_cart()
        logged_in_page.go_to_cart()
        cart_page = CartPage(driver)
        cart_page.proceed_to_checkout()
        checkout_page = CheckoutPage(driver)
        checkout_page.fill_checkout_form("John", "Doe", "12345")
        checkout_page.continue_checkout()
        assert checkout_page.is_element_present(CheckoutPageLocators.TOTAL_LABEL), "Страница Overview не загрузилась"

    @allure.story("Полный процесс")
    @allure.title("Тест №8: Завершение заказа")
    def test_finish_checkout(self, driver, logged_in_page):
        logged_in_page.add_item_to_cart()
        logged_in_page.go_to_cart()
        cart_page = CartPage(driver)
        cart_page.proceed_to_checkout()
        checkout_page = CheckoutPage(driver)
        checkout_page.fill_checkout_form("John", "Doe", "12345")
        checkout_page.continue_checkout()
        checkout_page.finish_checkout()
        assert checkout_page.is_checkout_complete(), "Заказ не завершён"
        assert "Thank you for your order!" in checkout_page.get_complete_message()


@allure.epic("SauceDemo Автотесты")
@allure.feature("Сортировка и выход")
class TestMisc:

    @allure.story("Сортировка")
    @allure.title("Тест №9: Сортировка товаров по цене (low to high)")
    def test_sort_by_price(self, driver, logged_in_page):
        logged_in_page.sort_by_price_low_to_high()
        prices = logged_in_page.get_item_prices()
        assert prices == sorted(prices), "Товары не отсортированы по возрастанию цены"

    @allure.story("Выход")
    @allure.title("Тест №10: Выход из системы")
    def test_logout(self, driver, logged_in_page):
        logged_in_page.logout()
        login_page = LoginPage(driver)
        assert login_page.is_element_present(LoginPageLocators.USERNAME_INPUT), "Не вернулись на страницу логина"