from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from .base_page import BasePage


class RegisterPage(BasePage):
    FIRSTNAME = (By.ID, "input-firstname")
    LASTNAME = (By.ID, "input-lastname")
    EMAIL = (By.ID, "input-email")
    PASSWORD = (By.ID, "input-password")
    AGREE = (By.CSS_SELECTOR, "#form-register input[name='agree']")
    SUBMIT = (By.CSS_SELECTOR, "#form-register button[type='submit']")
    FIELD_ERROR = (By.CSS_SELECTOR, "#form-register .invalid-feedback.d-block")

    def open(self):
        return self.open_route("account/register")

    def register(self, customer, agree=True):
        self.type(self.FIRSTNAME, customer["firstname"])
        self.type(self.LASTNAME, customer["lastname"])
        self.type(self.EMAIL, customer["email"])
        self.type(self.PASSWORD, customer["password"])
        if agree:
            self.click(self.AGREE)
        self.click(self.SUBMIT)

    def wait_for_success(self):
        self.wait.until(EC.url_contains("account/success"))
        return self.find((By.CSS_SELECTOR, "#content h1")).text

    def email_validation_message(self):
        """Browser-side (HTML5) validation message for the e-mail field, '' if valid."""
        return self.driver.execute_script("return arguments[0].validationMessage;", self.find(self.EMAIL))

    def field_errors(self):
        self.wait.until(EC.visibility_of_element_located(self.FIELD_ERROR))
        return [e.text for e in self.driver.find_elements(*self.FIELD_ERROR) if e.text]


class LoginPage(BasePage):
    EMAIL = (By.ID, "input-email")
    PASSWORD = (By.ID, "input-password")
    SUBMIT = (By.CSS_SELECTOR, "#form-login button[type='submit']")

    def open(self):
        return self.open_route("account/login")

    def login(self, email, password):
        self.type(self.EMAIL, email)
        self.type(self.PASSWORD, password)
        self.click(self.SUBMIT)


class AccountPage(BasePage):
    HEADINGS = (By.CSS_SELECTOR, "#content h1, #content h2")

    def wait_until_loaded(self):
        self.wait.until(EC.url_contains("account/account"))
        return [h.text for h in self.find_all(self.HEADINGS)]

    def logout(self):
        self.open_route("account/logout")
        return self.find((By.CSS_SELECTOR, "#content h1")).text
