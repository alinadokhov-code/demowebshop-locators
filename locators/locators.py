from selenium.webdriver.common.by import By

BASE_URL = "https://demowebshop.tricentis.com"
HOME = "/"
LOGIN = "/login"
REGISTER = "/register"

TAG_NAME = [
    ("Page body", HOME, By.TAG_NAME, "body"),
    ("First container block", HOME, By.TAG_NAME, "div"),
    ("Search form", HOME, By.TAG_NAME, "form"),
    ("Input field (search)", HOME, By.TAG_NAME, "input"),
    ("First link", HOME, By.TAG_NAME, "a"),
    ("Image (logo)", HOME, By.TAG_NAME, "img"),
    ("List (header links)", HOME, By.TAG_NAME, "ul"),
    ("List item", HOME, By.TAG_NAME, "li"),
    ("H2 heading", HOME, By.TAG_NAME, "h2"),
    ("Footer column H3 heading", HOME, By.TAG_NAME, "h3"),
]

CSS_SELECTOR = [
    ("Store logo", HOME, By.CSS_SELECTOR, "div.header-logo a img"),
    ("Register link in header", HOME, By.CSS_SELECTOR, ".header-links .ico-register"),
    ("Log in link in header", HOME, By.CSS_SELECTOR, ".header-links .ico-login"),
    ("Cart counter", HOME, By.CSS_SELECTOR, "#topcartlink .cart-qty"),
    ("Search field", HOME, By.CSS_SELECTOR, "#small-searchterms"),
    ("Search button", HOME, By.CSS_SELECTOR, "input.search-box-button"),
    ("First top menu item (Books)", HOME, By.CSS_SELECTOR, "ul.top-menu > li:first-child > a"),
    ("Link in Categories block", HOME, By.CSS_SELECTOR, ".block-category-navigation ul.list li a"),
    ("First product title", HOME, By.CSS_SELECTOR, ".product-item .product-title a"),
    ("Information column heading in footer", HOME, By.CSS_SELECTOR, ".footer .information h3"),
]

CLASS_NAME = [
    ("Logo block", HOME, By.CLASS_NAME, "header-logo"),
    ("Search field", HOME, By.CLASS_NAME, "search-box-text"),
    ("Top menu", HOME, By.CLASS_NAME, "top-menu"),
    ("Categories block", HOME, By.CLASS_NAME, "block-category-navigation"),
    ("Product card", HOME, By.CLASS_NAME, "product-item"),
    ("Product title", HOME, By.CLASS_NAME, "product-title"),
    ("Product price", HOME, By.CLASS_NAME, "actual-price"),
    ("Add to cart button in product card", HOME, By.CLASS_NAME, "product-box-add-to-cart-button"),
    ("Subscribe button", HOME, By.CLASS_NAME, "newsletter-subscribe-button"),
    ("Powered by block in footer", HOME, By.CLASS_NAME, "footer-poweredby"),
]

ID = [
    ("Search field", HOME, By.ID, "small-searchterms"),
    ("Shopping cart item", HOME, By.ID, "topcartlink"),
    ("Newsletter email field", HOME, By.ID, "newsletter-email"),
    ("Subscribe button", HOME, By.ID, "newsletter-subscribe-button"),
    ("Email field (login)", LOGIN, By.ID, "Email"),
    ("Password field (login)", LOGIN, By.ID, "Password"),
    ("Remember me checkbox", LOGIN, By.ID, "RememberMe"),
    ("First name field", REGISTER, By.ID, "FirstName"),
    ("Last name field", REGISTER, By.ID, "LastName"),
    ("Register button", REGISTER, By.ID, "register-button"),
]

ATTRIBUTE = [
    ("Search field by name", HOME, By.CSS_SELECTOR, "input[name='q']"),
    ("Register link by href", HOME, By.CSS_SELECTOR, "a[href='/register']"),
    ("Log in link by href", HOME, By.CSS_SELECTOR, "a[href='/login']"),
    ("Logo by alt", HOME, By.CSS_SELECTOR, "img[alt='Tricentis Demo Web Shop']"),
    ("Add to cart button by value", HOME, By.CSS_SELECTOR, "input[value='Add to cart']"),
    ("Wishlist link (href contains)", HOME, By.CSS_SELECTOR, "a[href*='wishlist']"),
    ("Newsletter field (id starts with)", HOME, By.CSS_SELECTOR, "input[id^='newsletter-email']"),
    ("Password field by type", LOGIN, By.CSS_SELECTOR, "input[type='password']"),
    ("Log in button by value", LOGIN, By.CSS_SELECTOR, "input[type='submit'][value='Log in']"),
    ("Female radio button by name+value", REGISTER, By.CSS_SELECTOR, "input[name='Gender'][value='F']"),
]

NAME = [
    ("Search field", HOME, By.NAME, "q"),
    ("Newsletter email field", HOME, By.NAME, "NewsletterEmail"),
    ("Email field (login)", LOGIN, By.NAME, "Email"),
    ("Password field (login)", LOGIN, By.NAME, "Password"),
    ("Remember me checkbox", LOGIN, By.NAME, "RememberMe"),
    ("Gender radio buttons", REGISTER, By.NAME, "Gender"),
    ("First name field", REGISTER, By.NAME, "FirstName"),
    ("Last name field", REGISTER, By.NAME, "LastName"),
    ("Confirm password field", REGISTER, By.NAME, "ConfirmPassword"),
    ("Register button", REGISTER, By.NAME, "register-button"),
]

XPATH = [
    ("Register link by class", HOME, By.XPATH, "//a[@class='ico-register']"),
    ("Log in link by text", HOME, By.XPATH, "//a[text()='Log in']"),
    ("Search field by id", HOME, By.XPATH, "//input[@id='small-searchterms']"),
    ("Computers menu item", HOME, By.XPATH, "//ul[@class='top-menu']//a[normalize-space()='Computers']"),
    ("Product title in card", HOME, By.XPATH, "//div[contains(@class,'product-item')]//h2/a"),
    ("Product price", HOME, By.XPATH, "//span[contains(@class,'actual-price')]"),
    ("Categories heading", HOME, By.XPATH, "//strong[text()='Categories']"),
    ("Subscribe button by value", HOME, By.XPATH, "//input[@value='Subscribe']"),
    ("Email field after label (following-sibling axis)", LOGIN, By.XPATH, "//label[@for='Email']/following-sibling::input"),
    ("Log in button (two conditions)", LOGIN, By.XPATH, "//input[@type='submit' and @value='Log in']"),
]

ALL = {
    "TAG_NAME": TAG_NAME,
    "CSS_SELECTOR": CSS_SELECTOR,
    "CLASS_NAME": CLASS_NAME,
    "ID": ID,
    "ATTRIBUTE": ATTRIBUTE,
    "NAME": NAME,
    "XPATH": XPATH,
}
