import pytest
from selenium.webdriver.common.by import By
from src.config import VALID_LOGIN_DATA, INVALID_LOGIN_DATA,BASE_URL
from src.utils.helper import click, type_text, get_text, wait_for_element
import time  # optional for small pauses



@pytest.mark.parametrize(
    "username,password,expected_field,expected_message",
    INVALID_LOGIN_DATA
)
def test_invalid_and_empty_login(driver, username, password, expected_field, expected_message):

    driver.get(BASE_URL)

    # Type username and password
    type_text(driver, By.ID, "username", username)
    type_text(driver, By.ID, "password", password)

    # Click login
    click(driver, By.ID, "loginBtn")

    # Validate messages
    if expected_field == "username":
        assert get_text(driver, By.ID, "usernameError") == expected_message
    elif expected_field == "password":
        assert get_text(driver, By.ID, "passwordError") == expected_message
    elif expected_field == "both":
        assert get_text(driver, By.ID, "usernameError") == "Username is required"
        assert get_text(driver, By.ID, "passwordError") == "Password is required"
    elif expected_field == "credential":
        assert get_text(driver, By.ID, "credentialError") == expected_message
