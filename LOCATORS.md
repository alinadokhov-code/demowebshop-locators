# Demo Web Shop Locators

Site: https://demowebshop.tricentis.com/  
Pages: `/` (home), `/login`, `/register`.

## Task 1. By.TAG_NAME

| # | Element | Page | Strategy | Value |
|---|---|---|---|---|
| 1 | Page body | `/` | `By.TAG_NAME` | `body` |
| 2 | First container block | `/` | `By.TAG_NAME` | `div` |
| 3 | Search form | `/` | `By.TAG_NAME` | `form` |
| 4 | Input field (search) | `/` | `By.TAG_NAME` | `input` |
| 5 | First link | `/` | `By.TAG_NAME` | `a` |
| 6 | Image (logo) | `/` | `By.TAG_NAME` | `img` |
| 7 | List (header links) | `/` | `By.TAG_NAME` | `ul` |
| 8 | List item | `/` | `By.TAG_NAME` | `li` |
| 9 | H2 heading | `/` | `By.TAG_NAME` | `h2` |
| 10 | Footer column H3 heading | `/` | `By.TAG_NAME` | `h3` |

## Task 1. By.CSS_SELECTOR

| # | Element | Page | Strategy | Value |
|---|---|---|---|---|
| 1 | Store logo | `/` | `By.CSS_SELECTOR` | `div.header-logo a img` |
| 2 | Register link in header | `/` | `By.CSS_SELECTOR` | `.header-links .ico-register` |
| 3 | Log in link in header | `/` | `By.CSS_SELECTOR` | `.header-links .ico-login` |
| 4 | Cart counter | `/` | `By.CSS_SELECTOR` | `#topcartlink .cart-qty` |
| 5 | Search field | `/` | `By.CSS_SELECTOR` | `#small-searchterms` |
| 6 | Search button | `/` | `By.CSS_SELECTOR` | `input.search-box-button` |
| 7 | First top menu item (Books) | `/` | `By.CSS_SELECTOR` | `ul.top-menu > li:first-child > a` |
| 8 | Link in Categories block | `/` | `By.CSS_SELECTOR` | `.block-category-navigation ul.list li a` |
| 9 | First product title | `/` | `By.CSS_SELECTOR` | `.product-item .product-title a` |
| 10 | Information column heading in footer | `/` | `By.CSS_SELECTOR` | `.footer .information h3` |

## Task 2. By.CLASS_NAME

| # | Element | Page | Strategy | Value |
|---|---|---|---|---|
| 1 | Logo block | `/` | `By.CLASS_NAME` | `header-logo` |
| 2 | Search field | `/` | `By.CLASS_NAME` | `search-box-text` |
| 3 | Top menu | `/` | `By.CLASS_NAME` | `top-menu` |
| 4 | Categories block | `/` | `By.CLASS_NAME` | `block-category-navigation` |
| 5 | Product card | `/` | `By.CLASS_NAME` | `product-item` |
| 6 | Product title | `/` | `By.CLASS_NAME` | `product-title` |
| 7 | Product price | `/` | `By.CLASS_NAME` | `actual-price` |
| 8 | Add to cart button in product card | `/` | `By.CLASS_NAME` | `product-box-add-to-cart-button` |
| 9 | Subscribe button | `/` | `By.CLASS_NAME` | `newsletter-subscribe-button` |
| 10 | Powered by block in footer | `/` | `By.CLASS_NAME` | `footer-poweredby` |

## Task 2. By.ID

| # | Element | Page | Strategy | Value |
|---|---|---|---|---|
| 1 | Search field | `/` | `By.ID` | `small-searchterms` |
| 2 | Shopping cart item | `/` | `By.ID` | `topcartlink` |
| 3 | Newsletter email field | `/` | `By.ID` | `newsletter-email` |
| 4 | Subscribe button | `/` | `By.ID` | `newsletter-subscribe-button` |
| 5 | Email field (login) | `/login` | `By.ID` | `Email` |
| 6 | Password field (login) | `/login` | `By.ID` | `Password` |
| 7 | Remember me checkbox | `/login` | `By.ID` | `RememberMe` |
| 8 | First name field | `/register` | `By.ID` | `FirstName` |
| 9 | Last name field | `/register` | `By.ID` | `LastName` |
| 10 | Register button | `/register` | `By.ID` | `register-button` |

## Task 2. Attributes (By.CSS_SELECTOR)

| # | Element | Page | Strategy | Value |
|---|---|---|---|---|
| 1 | Search field by name | `/` | `By.CSS_SELECTOR` | `input[name='q']` |
| 2 | Register link by href | `/` | `By.CSS_SELECTOR` | `a[href='/register']` |
| 3 | Log in link by href | `/` | `By.CSS_SELECTOR` | `a[href='/login']` |
| 4 | Logo by alt | `/` | `By.CSS_SELECTOR` | `img[alt='Tricentis Demo Web Shop']` |
| 5 | Add to cart button by value | `/` | `By.CSS_SELECTOR` | `input[value='Add to cart']` |
| 6 | Wishlist link (href contains) | `/` | `By.CSS_SELECTOR` | `a[href*='wishlist']` |
| 7 | Newsletter field (id starts with) | `/` | `By.CSS_SELECTOR` | `input[id^='newsletter-email']` |
| 8 | Password field by type | `/login` | `By.CSS_SELECTOR` | `input[type='password']` |
| 9 | Log in button by value | `/login` | `By.CSS_SELECTOR` | `input[type='submit'][value='Log in']` |
| 10 | Female radio button by name+value | `/register` | `By.CSS_SELECTOR` | `input[name='Gender'][value='F']` |

## Task 2. By.NAME

| # | Element | Page | Strategy | Value |
|---|---|---|---|---|
| 1 | Search field | `/` | `By.NAME` | `q` |
| 2 | Newsletter email field | `/` | `By.NAME` | `NewsletterEmail` |
| 3 | Email field (login) | `/login` | `By.NAME` | `Email` |
| 4 | Password field (login) | `/login` | `By.NAME` | `Password` |
| 5 | Remember me checkbox | `/login` | `By.NAME` | `RememberMe` |
| 6 | Gender radio buttons | `/register` | `By.NAME` | `Gender` |
| 7 | First name field | `/register` | `By.NAME` | `FirstName` |
| 8 | Last name field | `/register` | `By.NAME` | `LastName` |
| 9 | Confirm password field | `/register` | `By.NAME` | `ConfirmPassword` |
| 10 | Register button | `/register` | `By.NAME` | `register-button` |

## Task 2. By.XPATH

| # | Element | Page | Strategy | Value |
|---|---|---|---|---|
| 1 | Register link by class | `/` | `By.XPATH` | `//a[@class='ico-register']` |
| 2 | Log in link by text | `/` | `By.XPATH` | `//a[text()='Log in']` |
| 3 | Search field by id | `/` | `By.XPATH` | `//input[@id='small-searchterms']` |
| 4 | Computers menu item | `/` | `By.XPATH` | `//ul[@class='top-menu']//a[normalize-space()='Computers']` |
| 5 | Product title in card | `/` | `By.XPATH` | `//div[contains(@class,'product-item')]//h2/a` |
| 6 | Product price | `/` | `By.XPATH` | `//span[contains(@class,'actual-price')]` |
| 7 | Categories heading | `/` | `By.XPATH` | `//strong[text()='Categories']` |
| 8 | Subscribe button by value | `/` | `By.XPATH` | `//input[@value='Subscribe']` |
| 9 | Email field after label (following-sibling axis) | `/login` | `By.XPATH` | `//label[@for='Email']/following-sibling::input` |
| 10 | Log in button (two conditions) | `/login` | `By.XPATH` | `//input[@type='submit' and @value='Log in']` |
