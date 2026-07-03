"""Login scenarios for saucedemo.com."""

import pytest

from conftest import LOCKED_OUT_USER, PASSWORD, STANDARD_USER
from pages import InventoryPage, LoginPage


def test_valid_login_lands_on_products(driver):
    LoginPage(driver).open().login_as(STANDARD_USER, PASSWORD)
    assert InventoryPage(driver).is_loaded()


def test_wrong_password_shows_error(driver):
    page = LoginPage(driver).open()
    page.login_as(STANDARD_USER, "wrong-password")
    assert "do not match" in page.error_message()


def test_locked_out_user_is_blocked(driver):
    page = LoginPage(driver).open()
    page.login_as(LOCKED_OUT_USER, PASSWORD)
    assert "locked out" in page.error_message()


@pytest.mark.parametrize("username,password", [("", PASSWORD), (STANDARD_USER, "")])
def test_missing_credentials_show_error(driver, username, password):
    page = LoginPage(driver).open()
    page.login_as(username, password)
    assert "required" in page.error_message().lower()
