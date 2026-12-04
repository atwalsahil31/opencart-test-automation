from selenium.webdriver.common.by import By

from .base_page import BasePage


class SearchPage(BasePage):
    RESULT_NAMES = (By.CSS_SELECTOR, ".product-thumb .description h4 a")
    CONTENT = (By.CSS_SELECTOR, "#content")
    NO_RESULTS = "There is no product that matches the search criteria."

    def open(self, term):
        return self.open_route("product/search", search=term)

    def result_names(self):
        self.find(self.CONTENT)
        return [el.text.strip() for el in self.driver.find_elements(*self.RESULT_NAMES)]

    def content_text(self):
        return self.find(self.CONTENT).text

    def open_result(self, name):
        # Navigate via the result's link: a click can be intercepted by overlapping
        # elements in the product grid, which isn't what these tests check.
        link = self.find((By.XPATH, f"//div[contains(@class,'product-thumb')]//h4/a[normalize-space()='{name}']"))
        self.driver.get(link.get_attribute("href"))
        from .product_page import ProductPage
        return ProductPage(self.driver, self.base_url)
