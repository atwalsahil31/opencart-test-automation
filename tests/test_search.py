import pytest

from pages.home_page import HomePage
from pages.search_page import SearchPage


@pytest.mark.search
def test_tc04_search_from_header_returns_matches(driver, base_url):
    results = HomePage(driver, base_url).open().search("MacBook")
    names = results.result_names()
    assert "MacBook" in names
    assert all("macbook" in n.lower() for n in names)


@pytest.mark.search
def test_tc05_search_is_case_insensitive(driver, base_url):
    upper = SearchPage(driver, base_url).open("IPHONE").result_names()
    lower = SearchPage(driver, base_url).open("iphone").result_names()
    assert upper == lower and "iPhone" in upper


@pytest.mark.search
def test_tc06_search_with_no_match_shows_message(driver, base_url):
    page = SearchPage(driver, base_url).open("zzqx-no-such-product")
    assert page.result_names() == []
    assert page.NO_RESULTS in page.content_text()
