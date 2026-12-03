from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


BASE_USER = "standard_user"
PASSWORD = "secret_sauce"


def test_valid_login_opens_products_page(driver):
    login = LoginPage(driver)
    login.open()
    login.login(BASE_USER, PASSWORD)

    assert InventoryPage(driver).is_loaded()


def test_invalid_password_shows_error(driver):
    login = LoginPage(driver)
    login.open()
    login.login(BASE_USER, "wrong_password")

    assert "Username and password do not match" in login.error_text()
