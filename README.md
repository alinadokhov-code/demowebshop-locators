# Demo Web Shop — локаторы (Selenium + Python)

Домашнее задание: поиск локаторов на https://demowebshop.tricentis.com/

- **Задание 1:** 10 локаторов `By.TAG_NAME` и 10 `By.CSS_SELECTOR`
- **Задание 2:** по 10 локаторов `By.CLASS_NAME`, `By.ID`, по атрибутам, `By.NAME`, `By.XPATH`

Все локаторы: [`locators/locators.py`](locators/locators.py), таблица: [`LOCATORS.md`](LOCATORS.md).

## Запуск

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
pytest -v                       # без окна браузера: HEADLESS=1 pytest -v
```

Тест `tests/test_locators.py` открывает нужную страницу и проверяет, что каждый локатор находит элемент.
