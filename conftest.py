import os

import pytest
from selenium import webdriver


@pytest.fixture(scope="session")
def driver():
    options = webdriver.ChromeOptions()
    if os.getenv("HEADLESS", "0") == "1":
        options.add_argument("--headless=new")
    drv = webdriver.Chrome(options=options)
    drv.implicitly_wait(5)
    drv.maximize_window()
    yield drv
    drv.quit()


# ---------- Page Object tests (HW 5-6) ----------

from models.user import User
from pages.product_page import ProductPage
from pages.registration_page import RegistrationPage

LAPTOP = {"name": "14.1-inch Laptop", "path": "/141-inch-laptop"}


@pytest.fixture
def browser():
    """A fresh browser for every test, so tests don't depend on each other."""
    options = webdriver.ChromeOptions()
    if os.getenv("HEADLESS", "0") == "1":
        options.add_argument("--headless=new")
    drv = webdriver.Chrome(options=options)
    drv.maximize_window()
    yield drv
    drv.quit()


@pytest.fixture
def registered_user(browser):
    """Precondition for login: a user that already exists (and is logged out)."""
    user = User.random()
    RegistrationPage(browser).open().register(user)
    browser.delete_all_cookies()
    return user


@pytest.fixture
def product():
    return LAPTOP


@pytest.fixture
def cart_with_product(browser, product):
    """Precondition for removal: the product is already in the cart."""
    ProductPage(browser, product["path"]).open().add_to_cart()
    return product
