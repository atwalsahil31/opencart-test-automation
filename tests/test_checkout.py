import pytest

from pages.account_pages import RegisterPage
from pages.checkout_page import CheckoutPage
from pages.search_page import SearchPage


def open_macbook(driver, base_url):
    return SearchPage(driver, base_url).open("MacBook").open_result("MacBook")


@pytest.mark.account
def test_tc24_wishlist_asks_guest_to_log_in(driver, base_url):
    message = open_macbook(driver, base_url).add_to_wishlist()
    assert "You must login" in message


@pytest.mark.account
def test_tc25_logged_in_customer_adds_to_wishlist(driver, base_url, new_customer):
    RegisterPage(driver, base_url).open().register(new_customer)
    RegisterPage(driver, base_url).wait_for_success()
    message = open_macbook(driver, base_url).add_to_wishlist()
    assert "Success: You have added" in message and "wish list" in message


@pytest.mark.checkout
def test_tc26_checkout_offers_guest_and_register(driver, base_url):
    open_macbook(driver, base_url).add_to_cart()
    page = CheckoutPage(driver, base_url).open()
    assert page.heading() == "Checkout"
    assert page.has_guest_and_register_options()
