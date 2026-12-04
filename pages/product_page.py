from selenium.webdriver.common.by import By

from .base_page import BasePage


class ProductPage(BasePage):
    NAME = (By.CSS_SELECTOR, "#content h1")
    PRICE = (By.CSS_SELECTOR, "#content .price-new, #content .list-unstyled h2")
    QUANTITY = (By.CSS_SELECTOR, "#input-quantity")
    ADD_TO_CART = (By.CSS_SELECTOR, "#button-cart")

    def name(self):
        return self.find(self.NAME).text.strip()

    def price(self):
        return self.find(self.PRICE).text.strip()

    def add_to_cart(self, quantity=1):
        self.type(self.QUANTITY, str(quantity))
        self.click(self.ADD_TO_CART)
        return self.success_message()
