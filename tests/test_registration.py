from models.user import User
from pages.header import Header
from pages.registration_page import RegistrationPage


def test_registration_success(browser):
    user = User.random()
    registration_page = RegistrationPage(browser).open()

    registration_page.register(user)

    assert registration_page.result_message() == "Your registration completed"
    assert Header(browser).account_email() == user.email
