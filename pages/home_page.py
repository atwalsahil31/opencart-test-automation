from selenium.webdriver.common.by import By

from .base_page import BasePage


class HomePage(BasePage):
    LOGO = (By.CSS_SELECTOR, "#logo")
    SEARCH_INPUT = (By.CSS_SELECTOR, "#search input[name='search']")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "#search button")
    FEATURED = (By.CSS_SELECTOR, ".product-thumb")
    TOP_MENU = (By.CSS_SELECTOR, "#menu .nav-link")
    FEATURED_PRICES = (By.CSS_SELECTOR, ".product-thumb .price-new")

    def open(self):
        return self.open_route("common/home")

    def search(self, term):
        self.type(self.SEARCH_INPUT, term)
        self.click(self.SEARCH_BUTTON)
        from .search_page import SearchPage
        return SearchPage(self.driver, self.base_url)

    def featured_products(self):
        return self.find_all(self.FEATURED)

    def menu_items(self):
        return [el.text.strip() for el in self.find_all(self.TOP_MENU) if el.text.strip()]

    def featured_prices(self):
        return [el.text.strip() for el in self.find_all(self.FEATURED_PRICES)]
