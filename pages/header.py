from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class Header(BasePage):
    LOGIN_LINK = (By.CSS_SELECTOR, ".header-links .ico-login")
    REGISTER_LINK = (By.CSS_SELECTOR, ".header-links .ico-register")
    LOGOUT_LINK = (By.CSS_SELECTOR, ".header-links .ico-logout")
    ACCOUNT_LINK = (By.CSS_SELECTOR, ".header-links .account")

    def is_logged_in(self):
        return self.is_visible(self.LOGOUT_LINK)

    def account_email(self):
        return self.get_text(self.ACCOUNT_LINK)
