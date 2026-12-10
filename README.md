# Demo Web Shop — Locators (Selenium + Python)

Homework: finding locators on https://demowebshop.tricentis.com/

- **Task 1:** 10 `By.TAG_NAME` locators and 10 `By.CSS_SELECTOR` locators
- **Task 2:** 10 locators each for `By.CLASS_NAME`, `By.ID`, attributes, `By.NAME`, `By.XPATH`

All locators: [`locators/locators.py`](locators/locators.py), table: [`LOCATORS.md`](LOCATORS.md).

- **Task 5 (POM):** `LoginPage` + positive login test (checks *Log out* is shown), `RegistrationPage` + positive registration test
- **Task 6 (POM):** `ProductPage` / `CartPage` — add a product to the cart and remove it; each test uses its own browser and preconditions

```
pages/        BasePage, Header, LoginPage, RegistrationPage, ProductPage, CartPage
models/       User (random unique user)
tests/        test_login.py, test_registration.py, test_cart.py, test_locators.py
conftest.py   fixtures: browser, registered_user, product, cart_with_product
```

## Running

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pytest -v
```
