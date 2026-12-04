import pytest

from pages.category_page import CategoryPage
from pages.compare_page import ComparePage
from pages.home_page import HomePage
from pages.search_page import SearchPage

DESKTOPS = 20  # category id of "Desktops" in the demo catalogue


@pytest.mark.catalog
def test_tc19_category_page_lists_products(driver, base_url):
    page = CategoryPage(driver, base_url).open(DESKTOPS)
    assert page.heading() == "Desktops"
    assert len(page.find_all(page.PRODUCTS)) >= 1


@pytest.mark.catalog
def test_tc20_sort_by_price_low_to_high(driver, base_url):
    prices = CategoryPage(driver, base_url).open(DESKTOPS, sort="p.price", order="ASC").prices()
    assert len(prices) >= 2
    assert prices == sorted(prices)


@pytest.mark.catalog
def test_tc21_sort_by_name_a_to_z(driver, base_url):
    names = CategoryPage(driver, base_url).open(DESKTOPS, sort="pd.name", order="ASC").product_names()
    assert len(names) >= 2
    assert names == sorted(names, key=str.lower)


@pytest.mark.catalog
def test_tc22_switch_currency_to_euro(driver, base_url):
    home = HomePage(driver, base_url).open()
    home.switch_currency("EUR")
    home.wait_for_text(home.FEATURED, "€")
    prices = home.featured_prices()
    assert prices and all("€" in p and "$" not in p for p in prices)


@pytest.mark.catalog
def test_tc23_add_product_to_comparison(driver, base_url):
    product = SearchPage(driver, base_url).open("MacBook").open_result("MacBook")
    assert "product comparison" in product.add_to_compare()
    compare = ComparePage(driver, base_url).open()
    assert compare.heading() == "Product Comparison"
    assert "MacBook" in compare.product_names()
