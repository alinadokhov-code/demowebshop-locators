"""Локаторы для https://demowebshop.tricentis.com/

Каждый локатор: (описание элемента, страница, стратегия By, значение).
Задание 1: TAG_NAME и CSS_SELECTOR (по 10).
Задание 2: CLASS_NAME, ID, атрибуты (CSS), NAME, XPATH (по 10).
"""
from selenium.webdriver.common.by import By

BASE_URL = "https://demowebshop.tricentis.com"
HOME = "/"
LOGIN = "/login"
REGISTER = "/register"

# ---------- Задание 1 ----------

TAG_NAME = [
    ("Тело страницы", HOME, By.TAG_NAME, "body"),
    ("Первый блок-контейнер", HOME, By.TAG_NAME, "div"),
    ("Форма поиска", HOME, By.TAG_NAME, "form"),
    ("Поле ввода (поиск)", HOME, By.TAG_NAME, "input"),
    ("Первая ссылка", HOME, By.TAG_NAME, "a"),
    ("Картинка (логотип)", HOME, By.TAG_NAME, "img"),
    ("Список (ссылки в шапке)", HOME, By.TAG_NAME, "ul"),
    ("Элемент списка", HOME, By.TAG_NAME, "li"),
    ("Заголовок h2", HOME, By.TAG_NAME, "h2"),
    ("Заголовок колонки футера h3", HOME, By.TAG_NAME, "h3"),
]

CSS_SELECTOR = [
    ("Логотип магазина", HOME, By.CSS_SELECTOR, "div.header-logo a img"),
    ("Ссылка Register в шапке", HOME, By.CSS_SELECTOR, ".header-links .ico-register"),
    ("Ссылка Log in в шапке", HOME, By.CSS_SELECTOR, ".header-links .ico-login"),
    ("Счётчик корзины", HOME, By.CSS_SELECTOR, "#topcartlink .cart-qty"),
    ("Поле поиска", HOME, By.CSS_SELECTOR, "#small-searchterms"),
    ("Кнопка Search", HOME, By.CSS_SELECTOR, "input.search-box-button"),
    ("Первый пункт верхнего меню (Books)", HOME, By.CSS_SELECTOR, "ul.top-menu > li:first-child > a"),
    ("Ссылка в блоке Categories", HOME, By.CSS_SELECTOR, ".block-category-navigation ul.list li a"),
    ("Название первого товара", HOME, By.CSS_SELECTOR, ".product-item .product-title a"),
    ("Заголовок колонки Information в футере", HOME, By.CSS_SELECTOR, ".footer .information h3"),
]

# ---------- Задание 2 ----------

CLASS_NAME = [
    ("Блок логотипа", HOME, By.CLASS_NAME, "header-logo"),
    ("Поле поиска", HOME, By.CLASS_NAME, "search-box-text"),
    ("Верхнее меню", HOME, By.CLASS_NAME, "top-menu"),
    ("Блок Categories", HOME, By.CLASS_NAME, "block-category-navigation"),
    ("Карточка товара", HOME, By.CLASS_NAME, "product-item"),
    ("Название товара", HOME, By.CLASS_NAME, "product-title"),
    ("Цена товара", HOME, By.CLASS_NAME, "actual-price"),
    ("Кнопка Add to cart в карточке", HOME, By.CLASS_NAME, "product-box-add-to-cart-button"),
    ("Кнопка Subscribe", HOME, By.CLASS_NAME, "newsletter-subscribe-button"),
    ("Блок Powered by в футере", HOME, By.CLASS_NAME, "footer-poweredby"),
]

ID = [
    ("Поле поиска", HOME, By.ID, "small-searchterms"),
    ("Пункт Shopping cart", HOME, By.ID, "topcartlink"),
    ("Поле email рассылки", HOME, By.ID, "newsletter-email"),
    ("Кнопка Subscribe", HOME, By.ID, "newsletter-subscribe-button"),
    ("Поле Email (логин)", LOGIN, By.ID, "Email"),
    ("Поле Password (логин)", LOGIN, By.ID, "Password"),
    ("Чекбокс Remember me", LOGIN, By.ID, "RememberMe"),
    ("Поле First name", REGISTER, By.ID, "FirstName"),
    ("Поле Last name", REGISTER, By.ID, "LastName"),
    ("Кнопка Register", REGISTER, By.ID, "register-button"),
]

# Поиск по атрибутам (CSS attribute selectors: =, ^=, *=, $=)
ATTRIBUTE = [
    ("Поле поиска по name", HOME, By.CSS_SELECTOR, "input[name='q']"),
    ("Ссылка Register по href", HOME, By.CSS_SELECTOR, "a[href='/register']"),
    ("Ссылка Log in по href", HOME, By.CSS_SELECTOR, "a[href='/login']"),
    ("Логотип по alt", HOME, By.CSS_SELECTOR, "img[alt='Tricentis Demo Web Shop']"),
    ("Кнопка Add to cart по value", HOME, By.CSS_SELECTOR, "input[value='Add to cart']"),
    ("Ссылка Wishlist (href содержит)", HOME, By.CSS_SELECTOR, "a[href*='wishlist']"),
    ("Поле рассылки (id начинается с)", HOME, By.CSS_SELECTOR, "input[id^='newsletter-email']"),
    ("Поле пароля по type", LOGIN, By.CSS_SELECTOR, "input[type='password']"),
    ("Кнопка Log in по value", LOGIN, By.CSS_SELECTOR, "input[type='submit'][value='Log in']"),
    ("Радиокнопка Female по name+value", REGISTER, By.CSS_SELECTOR, "input[name='Gender'][value='F']"),
]

NAME = [
    ("Поле поиска", HOME, By.NAME, "q"),
    ("Поле email рассылки", HOME, By.NAME, "NewsletterEmail"),
    ("Поле Email (логин)", LOGIN, By.NAME, "Email"),
    ("Поле Password (логин)", LOGIN, By.NAME, "Password"),
    ("Чекбокс Remember me", LOGIN, By.NAME, "RememberMe"),
    ("Радиокнопки Gender", REGISTER, By.NAME, "Gender"),
    ("Поле First name", REGISTER, By.NAME, "FirstName"),
    ("Поле Last name", REGISTER, By.NAME, "LastName"),
    ("Поле Confirm password", REGISTER, By.NAME, "ConfirmPassword"),
    ("Кнопка Register", REGISTER, By.NAME, "register-button"),
]

XPATH = [
    ("Ссылка Register по классу", HOME, By.XPATH, "//a[@class='ico-register']"),
    ("Ссылка Log in по тексту", HOME, By.XPATH, "//a[text()='Log in']"),
    ("Поле поиска по id", HOME, By.XPATH, "//input[@id='small-searchterms']"),
    ("Пункт меню Computers", HOME, By.XPATH, "//ul[@class='top-menu']//a[normalize-space()='Computers']"),
    ("Название товара в карточке", HOME, By.XPATH, "//div[contains(@class,'product-item')]//h2/a"),
    ("Цена товара", HOME, By.XPATH, "//span[contains(@class,'actual-price')]"),
    ("Заголовок Categories", HOME, By.XPATH, "//strong[text()='Categories']"),
    ("Кнопка Subscribe по value", HOME, By.XPATH, "//input[@value='Subscribe']"),
    ("Поле Email после label (ось following-sibling)", LOGIN, By.XPATH, "//label[@for='Email']/following-sibling::input"),
    ("Кнопка Log in (два условия)", LOGIN, By.XPATH, "//input[@type='submit' and @value='Log in']"),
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
