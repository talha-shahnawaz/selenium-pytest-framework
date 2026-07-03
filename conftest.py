"""Shared fixtures: headless Chrome WebDriver with sensible defaults."""

import os

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages import LoginPage

STANDARD_USER = "standard_user"
LOCKED_OUT_USER = "locked_out_user"
PASSWORD = "secret_sauce"  # public demo credentials from saucedemo.com


@pytest.fixture
def driver():
    options = Options()
    if os.environ.get("HEADLESS", "1") != "0":
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1400,1000")
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()


@pytest.fixture
def logged_in(driver):
    """Driver already logged in as the standard demo user."""
    LoginPage(driver).open().login_as(STANDARD_USER, PASSWORD)
    return driver
