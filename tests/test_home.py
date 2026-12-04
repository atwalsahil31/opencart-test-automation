import pytest

from pages.home_page import HomePage


@pytest.mark.smoke
def test_tc01_home_page_loads(driver, base_url):
    home = HomePage(driver, base_url).open()
    assert home.find(home.LOGO).is_displayed()
    assert "Your Store" in home.title


@pytest.mark.smoke
def test_tc02_featured_products_are_listed(driver, base_url):
    home = HomePage(driver, base_url).open()
    assert len(home.featured_products()) >= 4


@pytest.mark.smoke
def test_tc03_top_menu_has_categories(driver, base_url):
    home = HomePage(driver, base_url).open()
    items = home.menu_items()
    for category in ("Desktops", "Laptops & Notebooks", "Components"):
        assert category in items
