from selenium.webdriver.common.by import By

from .base_page import BasePage


class ComparePage(BasePage):
    HEADING = (By.CSS_SELECTOR, "#content h1")
    PRODUCT_NAMES = (By.CSS_SELECTOR, "#content table td a strong")

    def open(self):
        return self.open_route("product/compare")

    def heading(self):
        return self.find(self.HEADING).text.strip()

    def product_names(self):
        return [el.text.strip() for el in self.find_all(self.PRODUCT_NAMES)]
