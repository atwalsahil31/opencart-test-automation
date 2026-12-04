from selenium.webdriver.common.by import By

from .base_page import BasePage


class CheckoutPage(BasePage):
    HEADING = (By.CSS_SELECTOR, "#content h1")
    GUEST_OPTION = (By.ID, "input-guest")
    REGISTER_OPTION = (By.ID, "input-register")

    def open(self):
        return self.open_route("checkout/checkout")

    def heading(self):
        return self.find(self.HEADING).text.strip()

    def has_guest_and_register_options(self):
        return bool(self.driver.find_elements(*self.GUEST_OPTION)) and bool(self.driver.find_elements(*self.REGISTER_OPTION))
