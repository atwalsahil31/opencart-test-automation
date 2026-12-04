import pytest

from pages.cart_page import CartPage
from pages.search_page import SearchPage


def add_macbook(driver, base_url, quantity=1):
    product = SearchPage(driver, base_url).open("MacBook").open_result("MacBook")
    assert product.name() == "MacBook"
    return product.add_to_cart(quantity)


@pytest.mark.cart
def test_tc07_product_page_shows_name_and_price(driver, base_url):
    product = SearchPage(driver, base_url).open("MacBook").open_result("MacBook")
    assert product.name() == "MacBook"
    assert product.price().startswith("$")


@pytest.mark.cart
def test_tc08_add_to_cart_shows_success(driver, base_url):
    message = add_macbook(driver, base_url)
    assert "Success: You have added" in message and "MacBook" in message


@pytest.mark.cart
def test_tc09_cart_lists_added_product(driver, base_url):
    add_macbook(driver, base_url, quantity=2)
    cart = CartPage(driver, base_url).open()
    assert "MacBook" in cart.product_names()
    assert cart.quantity() == 2


@pytest.mark.cart
def test_tc10_update_quantity_in_cart(driver, base_url):
    add_macbook(driver, base_url)
    cart = CartPage(driver, base_url).open()
    assert "modified your shopping cart" in cart.set_quantity(3)
    assert CartPage(driver, base_url).open().quantity() == 3


@pytest.mark.cart
def test_tc11_remove_product_empties_cart(driver, base_url):
    add_macbook(driver, base_url)
    cart = CartPage(driver, base_url).open()
    cart.remove()
    assert CartPage(driver, base_url).open().is_empty()


@pytest.mark.cart
def test_tc12_new_session_starts_with_empty_cart(driver, base_url):
    assert CartPage(driver, base_url).open().is_empty()
