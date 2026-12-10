from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CartPage(BasePage):
    PATH = "/cart"

    PRODUCT_NAMES = (By.CSS_SELECTOR, ".cart-item-row .product-name")
    UPDATE_CART_BUTTON = (By.NAME, "updatecart")
    EMPTY_CART_MESSAGE = (By.CSS_SELECTOR, ".order-summary-content")

    @staticmethod
    def _remove_checkbox(product_name):
        return (By.XPATH,
                f"//tr[contains(@class,'cart-item-row')][.//a[@class='product-name' and normalize-space()='{product_name}']]"
                f"//input[@name='removefromcart']")

    def product_names(self):
        return [element.text.strip() for element in self.find_all(self.PRODUCT_NAMES)]

    def has_product(self, product_name):
        return product_name in self.product_names()

    def remove_product(self, product_name):
        self.click(self._remove_checkbox(product_name))
        old_button = self.find(self.UPDATE_CART_BUTTON)
        old_button.click()
        # the cart page reloads after "Update shopping cart" - wait for the new page
        self.wait.until(EC.staleness_of(old_button))
