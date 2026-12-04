import re

from selenium.webdriver.common.by import By

from .base_page import BasePage


class CategoryPage(BasePage):
    HEADING = (By.CSS_SELECTOR, "#content h2")
    PRODUCTS = (By.CSS_SELECTOR, "#product-list .product-thumb")
    NAMES = (By.CSS_SELECTOR, "#product-list .product-thumb h4 a")
    PRICES = (By.CSS_SELECTOR, "#product-list .product-thumb .price-new")

    def open(self, path, **params):
        return self.open_route("product/category", path=path, **params)

    def heading(self):
        return self.find(self.HEADING).text.strip()

    def product_names(self):
        return [el.text.strip() for el in self.find_all(self.NAMES)]

    def prices(self):
        """Displayed (special-aware) prices as floats, in page order."""
        return [float(re.sub(r"[^\d.]", "", el.text)) for el in self.find_all(self.PRICES)]
