from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class ProductPage(BasePage):
    PRODUCT_NAME = (By.CSS_SELECTOR, ".product-name h1")
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, ".add-to-cart-button")
    SUCCESS_NOTIFICATION = (By.CSS_SELECTOR, "#bar-notification.success")

    def __init__(self, driver, path):
        super().__init__(driver)
        self.PATH = path

    def name(self):
        return self.get_text(self.PRODUCT_NAME)

    def add_to_cart(self):
        self.click(self.ADD_TO_CART_BUTTON)
        self.find(self.SUCCESS_NOTIFICATION)
        self.wait.until(EC.invisibility_of_element_located(self.SUCCESS_NOTIFICATION))
