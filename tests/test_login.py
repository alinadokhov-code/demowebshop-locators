from pages.header import Header
from pages.login_page import LoginPage


def test_login_success(browser, registered_user):
    LoginPage(browser).open().login(registered_user)

    header = Header(browser)
    assert header.is_logged_in(), "Log out link is not displayed after login"
    assert header.account_email() == registered_user.email
