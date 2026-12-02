import pytest

from locators.locators import ALL, BASE_URL

CASES = [
    pytest.param(page, by, value, id=f"{group}-{i}-{value}")
    for group, items in ALL.items()
    for i, (_desc, page, by, value) in enumerate(items, start=1)
]


@pytest.mark.parametrize("page, by, value", CASES)
def test_locator_finds_element(driver, page, by, value):
    url = BASE_URL + page
    if driver.current_url.rstrip("/") != url.rstrip("/"):
        driver.get(url)
    elements = driver.find_elements(by, value)
    assert elements, f"Not found: {by}={value!r} on {url}"


def test_ten_locators_per_strategy():
    for group, items in ALL.items():
        assert len(items) == 10, group
