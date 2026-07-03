# selenium-pytest-framework

A UI test automation framework built with **Selenium WebDriver**, **pytest** and the **Page Object Model**, run against [saucedemo.com](https://www.saucedemo.com) (a public demo shop built for test practice).

Built to demonstrate the automation patterns I used manually as a QA Engineer: clean separation of page logic from test logic, fixtures for setup/teardown, and tests that read like the scenarios they cover.

## What's covered

- **Login** — valid login, invalid password, locked-out user
- **Inventory** — product listing, sorting by price
- **Cart** — add to cart, badge count, remove item

## Design

```
pages.py        # Page objects: LoginPage, InventoryPage, CartPage
conftest.py     # WebDriver fixture (headless Chrome), base URL config
test_login.py   # Login scenarios
test_shop.py    # Inventory + cart scenarios
pytest.ini      # Markers and defaults
```

Page objects expose *behaviour* (`login_as`, `add_to_cart`) rather than raw locators, so a UI change means fixing one file, not every test.

## Run it

```bash
pip install -r requirements.txt
pytest -v
```

Runs headless by default. Set `HEADLESS=0` to watch the browser:

```bash
HEADLESS=0 pytest -v
```
