import pytest
from selenium.webdriver.common.by import By
from src.config import VALID_LOGIN_DATA, INVALID_LOGIN_DATA,BASE_URL
from src.utils.helper import click, type_text, get_text, wait_for_element
import time  # optional for small pauses


def test_valid_login(driver):

    driver.get(BASE_URL)

    type_text(driver, By.ID, "username", VALID_LOGIN_DATA["username"])
    type_text(driver, By.ID, "password", VALID_LOGIN_DATA["password"])
    click(driver, By.ID, "loginBtn")

    assert "dashboard" in driver.current_url.lower()

