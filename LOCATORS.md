# Локаторы Demo Web Shop

Сайт: https://demowebshop.tricentis.com/  
Страницы: `/` (главная), `/login`, `/register`.

## Задание 1. By.TAG_NAME

| # | Элемент | Страница | Стратегия | Значение |
|---|---|---|---|---|
| 1 | Тело страницы | `/` | `By.TAG_NAME` | `body` |
| 2 | Первый блок-контейнер | `/` | `By.TAG_NAME` | `div` |
| 3 | Форма поиска | `/` | `By.TAG_NAME` | `form` |
| 4 | Поле ввода (поиск) | `/` | `By.TAG_NAME` | `input` |
| 5 | Первая ссылка | `/` | `By.TAG_NAME` | `a` |
| 6 | Картинка (логотип) | `/` | `By.TAG_NAME` | `img` |
| 7 | Список (ссылки в шапке) | `/` | `By.TAG_NAME` | `ul` |
| 8 | Элемент списка | `/` | `By.TAG_NAME` | `li` |
| 9 | Заголовок h2 | `/` | `By.TAG_NAME` | `h2` |
| 10 | Заголовок колонки футера h3 | `/` | `By.TAG_NAME` | `h3` |

## Задание 1. By.CSS_SELECTOR

| # | Элемент | Страница | Стратегия | Значение |
|---|---|---|---|---|
| 1 | Логотип магазина | `/` | `By.CSS_SELECTOR` | `div.header-logo a img` |
| 2 | Ссылка Register в шапке | `/` | `By.CSS_SELECTOR` | `.header-links .ico-register` |
| 3 | Ссылка Log in в шапке | `/` | `By.CSS_SELECTOR` | `.header-links .ico-login` |
| 4 | Счётчик корзины | `/` | `By.CSS_SELECTOR` | `#topcartlink .cart-qty` |
| 5 | Поле поиска | `/` | `By.CSS_SELECTOR` | `#small-searchterms` |
| 6 | Кнопка Search | `/` | `By.CSS_SELECTOR` | `input.search-box-button` |
| 7 | Первый пункт верхнего меню (Books) | `/` | `By.CSS_SELECTOR` | `ul.top-menu > li:first-child > a` |
| 8 | Ссылка в блоке Categories | `/` | `By.CSS_SELECTOR` | `.block-category-navigation ul.list li a` |
| 9 | Название первого товара | `/` | `By.CSS_SELECTOR` | `.product-item .product-title a` |
| 10 | Заголовок колонки Information в футере | `/` | `By.CSS_SELECTOR` | `.footer .information h3` |

## Задание 2. By.CLASS_NAME

| # | Элемент | Страница | Стратегия | Значение |
|---|---|---|---|---|
| 1 | Блок логотипа | `/` | `By.CLASS_NAME` | `header-logo` |
| 2 | Поле поиска | `/` | `By.CLASS_NAME` | `search-box-text` |
| 3 | Верхнее меню | `/` | `By.CLASS_NAME` | `top-menu` |
| 4 | Блок Categories | `/` | `By.CLASS_NAME` | `block-category-navigation` |
| 5 | Карточка товара | `/` | `By.CLASS_NAME` | `product-item` |
| 6 | Название товара | `/` | `By.CLASS_NAME` | `product-title` |
| 7 | Цена товара | `/` | `By.CLASS_NAME` | `actual-price` |
| 8 | Кнопка Add to cart в карточке | `/` | `By.CLASS_NAME` | `product-box-add-to-cart-button` |
| 9 | Кнопка Subscribe | `/` | `By.CLASS_NAME` | `newsletter-subscribe-button` |
| 10 | Блок Powered by в футере | `/` | `By.CLASS_NAME` | `footer-poweredby` |

## Задание 2. By.ID

| # | Элемент | Страница | Стратегия | Значение |
|---|---|---|---|---|
| 1 | Поле поиска | `/` | `By.ID` | `small-searchterms` |
| 2 | Пункт Shopping cart | `/` | `By.ID` | `topcartlink` |
| 3 | Поле email рассылки | `/` | `By.ID` | `newsletter-email` |
| 4 | Кнопка Subscribe | `/` | `By.ID` | `newsletter-subscribe-button` |
| 5 | Поле Email (логин) | `/login` | `By.ID` | `Email` |
| 6 | Поле Password (логин) | `/login` | `By.ID` | `Password` |
| 7 | Чекбокс Remember me | `/login` | `By.ID` | `RememberMe` |
| 8 | Поле First name | `/register` | `By.ID` | `FirstName` |
| 9 | Поле Last name | `/register` | `By.ID` | `LastName` |
| 10 | Кнопка Register | `/register` | `By.ID` | `register-button` |

## Задание 2. Поиск по атрибутам (By.CSS_SELECTOR)

| # | Элемент | Страница | Стратегия | Значение |
|---|---|---|---|---|
| 1 | Поле поиска по name | `/` | `By.CSS_SELECTOR` | `input[name='q']` |
| 2 | Ссылка Register по href | `/` | `By.CSS_SELECTOR` | `a[href='/register']` |
| 3 | Ссылка Log in по href | `/` | `By.CSS_SELECTOR` | `a[href='/login']` |
| 4 | Логотип по alt | `/` | `By.CSS_SELECTOR` | `img[alt='Tricentis Demo Web Shop']` |
| 5 | Кнопка Add to cart по value | `/` | `By.CSS_SELECTOR` | `input[value='Add to cart']` |
| 6 | Ссылка Wishlist (href содержит) | `/` | `By.CSS_SELECTOR` | `a[href*='wishlist']` |
| 7 | Поле рассылки (id начинается с) | `/` | `By.CSS_SELECTOR` | `input[id^='newsletter-email']` |
| 8 | Поле пароля по type | `/login` | `By.CSS_SELECTOR` | `input[type='password']` |
| 9 | Кнопка Log in по value | `/login` | `By.CSS_SELECTOR` | `input[type='submit'][value='Log in']` |
| 10 | Радиокнопка Female по name+value | `/register` | `By.CSS_SELECTOR` | `input[name='Gender'][value='F']` |

## Задание 2. By.NAME

| # | Элемент | Страница | Стратегия | Значение |
|---|---|---|---|---|
| 1 | Поле поиска | `/` | `By.NAME` | `q` |
| 2 | Поле email рассылки | `/` | `By.NAME` | `NewsletterEmail` |
| 3 | Поле Email (логин) | `/login` | `By.NAME` | `Email` |
| 4 | Поле Password (логин) | `/login` | `By.NAME` | `Password` |
| 5 | Чекбокс Remember me | `/login` | `By.NAME` | `RememberMe` |
| 6 | Радиокнопки Gender | `/register` | `By.NAME` | `Gender` |
| 7 | Поле First name | `/register` | `By.NAME` | `FirstName` |
| 8 | Поле Last name | `/register` | `By.NAME` | `LastName` |
| 9 | Поле Confirm password | `/register` | `By.NAME` | `ConfirmPassword` |
| 10 | Кнопка Register | `/register` | `By.NAME` | `register-button` |

## Задание 2. By.XPATH

| # | Элемент | Страница | Стратегия | Значение |
|---|---|---|---|---|
| 1 | Ссылка Register по классу | `/` | `By.XPATH` | `//a[@class='ico-register']` |
| 2 | Ссылка Log in по тексту | `/` | `By.XPATH` | `//a[text()='Log in']` |
| 3 | Поле поиска по id | `/` | `By.XPATH` | `//input[@id='small-searchterms']` |
| 4 | Пункт меню Computers | `/` | `By.XPATH` | `//ul[@class='top-menu']//a[normalize-space()='Computers']` |
| 5 | Название товара в карточке | `/` | `By.XPATH` | `//div[contains(@class,'product-item')]//h2/a` |
| 6 | Цена товара | `/` | `By.XPATH` | `//span[contains(@class,'actual-price')]` |
| 7 | Заголовок Categories | `/` | `By.XPATH` | `//strong[text()='Categories']` |
| 8 | Кнопка Subscribe по value | `/` | `By.XPATH` | `//input[@value='Subscribe']` |
| 9 | Поле Email после label (ось following-sibling) | `/login` | `By.XPATH` | `//label[@for='Email']/following-sibling::input` |
| 10 | Кнопка Log in (два условия) | `/login` | `By.XPATH` | `//input[@type='submit' and @value='Log in']` |

