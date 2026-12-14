from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_sd01_login_success(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    assert inventory_page.get_title() == "Products"


def test_sd02_login_locked_out_user(driver):
    login_page = LoginPage(driver)

    login_page.open()
    login_page.login("locked_out_user", "secret_sauce")

    assert "locked out" in login_page.get_error_text().lower()


def test_sd03_add_item_to_cart(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    inventory_page.add_backpack_to_cart()

    assert inventory_page.get_cart_count() == "1"
