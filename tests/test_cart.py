from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


def test_add_backpack_to_cart(driver):
    login = LoginPage(driver)
    login.open()
    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    assert inventory.is_loaded()
    inventory.add_backpack_to_cart()
    inventory.open_cart()

    assert "Sauce Labs Backpack" in CartPage(driver).item_names()
