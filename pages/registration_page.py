from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class RegistrationPage(BasePage):
    PATH = "/register"

    GENDER_FEMALE = (By.ID, "gender-female")
    GENDER_MALE = (By.ID, "gender-male")
    FIRST_NAME_INPUT = (By.ID, "FirstName")
    LAST_NAME_INPUT = (By.ID, "LastName")
    EMAIL_INPUT = (By.ID, "Email")
    PASSWORD_INPUT = (By.ID, "Password")
    CONFIRM_PASSWORD_INPUT = (By.ID, "ConfirmPassword")
    REGISTER_BUTTON = (By.ID, "register-button")
    RESULT_MESSAGE = (By.CSS_SELECTOR, ".registration-result-page .result")
    CONTINUE_BUTTON = (By.CSS_SELECTOR, "input.register-continue-button")

    def register(self, user):
        self.click(self.GENDER_FEMALE if user.gender == "F" else self.GENDER_MALE)
        self.fill(self.FIRST_NAME_INPUT, user.first_name)
        self.fill(self.LAST_NAME_INPUT, user.last_name)
        self.fill(self.EMAIL_INPUT, user.email)
        self.fill(self.PASSWORD_INPUT, user.password)
        self.fill(self.CONFIRM_PASSWORD_INPUT, user.password)
        self.click(self.REGISTER_BUTTON)

    def result_message(self):
        return self.get_text(self.RESULT_MESSAGE)
