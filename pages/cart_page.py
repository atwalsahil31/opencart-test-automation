from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from .base_page import BasePage


class CartPage(BasePage):
    CONTENT = (By.CSS_SELECTOR, "#content")
    PRODUCT_LINKS = (By.CSS_SELECTOR, "#shopping-cart tbody td.text-start a")
    QUANTITY_INPUTS = (By.CSS_SELECTOR, "#shopping-cart input[name='quantity']")
    UPDATE_BUTTONS = (By.CSS_SELECTOR, "#shopping-cart button[formaction*='cart.edit']")
    REMOVE_BUTTONS = (By.CSS_SELECTOR, "#shopping-cart button[formaction*='cart.remove']")
    EMPTY_TEXT = "Your shopping cart is empty!"

    def open(self):
        return self.open_route("checkout/cart")

    def product_names(self):
        return [el.text.strip() for el in self.find_all(self.PRODUCT_LINKS) if el.text.strip()]

    def quantity(self, row=0):
        return int(self.find_all(self.QUANTITY_INPUTS)[row].get_attribute("value"))

    def set_quantity(self, qty, row=0):
        field = self.find_all(self.QUANTITY_INPUTS)[row]
        field.clear()
        field.send_keys(str(qty))
        self.find_all(self.UPDATE_BUTTONS)[row].click()
        return self.success_message()

    def remove(self, row=0):
        self.find_all(self.REMOVE_BUTTONS)[row].click()
        self.wait.until(EC.text_to_be_present_in_element(self.CONTENT, self.EMPTY_TEXT))

    def is_empty(self):
        return self.EMPTY_TEXT in self.find(self.CONTENT).text
