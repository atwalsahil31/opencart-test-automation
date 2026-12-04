from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    """Shared helpers for every OpenCart storefront page."""

    TIMEOUT = 15
    ALERT_SUCCESS = (By.CSS_SELECTOR, "#alert .alert-success")
    ALERT_DANGER = (By.CSS_SELECTOR, "#alert .alert-danger")
    CART_TOTAL = (By.CSS_SELECTOR, "#header-cart button")
    CURRENCY_TOGGLE = (By.CSS_SELECTOR, "#form-currency .dropdown-toggle")

    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(driver, self.TIMEOUT)

    def open_route(self, route, **params):
        query = "&".join(f"{k}={v}" for k, v in params.items())
        url = f"{self.base_url}index.php?route={route}"
        if query:
            url += "&" + query
        self.driver.get(url)
        return self

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):
        self.wait.until(EC.presence_of_all_elements_located(locator))
        return self.driver.find_elements(*locator)

    def click(self, locator):
        el = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", el)
        el.click()

    def type(self, locator, text):
        el = self.find(locator)
        el.clear()
        el.send_keys(text)

    def success_message(self):
        return self.find(self.ALERT_SUCCESS).text

    def error_message(self):
        return self.find(self.ALERT_DANGER).text

    def wait_for_text(self, locator, text):
        self.wait.until(EC.text_to_be_present_in_element(locator, text))

    def cart_summary(self):
        return self.find(self.CART_TOTAL).text

    def switch_currency(self, code):
        """Pick a currency from the header dropdown; the page reloads with converted prices."""
        self.click(self.CURRENCY_TOGGLE)
        self.click((By.CSS_SELECTOR, f"#form-currency a[href='{code}']"))

    @property
    def title(self):
        return self.driver.title
