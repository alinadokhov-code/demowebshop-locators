# Demo Web Shop — Locators (Selenium + Python)

Homework: finding locators on https://demowebshop.tricentis.com/

- **Task 1:** 10 `By.TAG_NAME` locators and 10 `By.CSS_SELECTOR` locators
- **Task 2:** 10 locators each for `By.CLASS_NAME`, `By.ID`, attributes, `By.NAME`, `By.XPATH`

All locators: [`locators/locators.py`](locators/locators.py), table: [`LOCATORS.md`](LOCATORS.md).

## Running

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pytest -v
```
