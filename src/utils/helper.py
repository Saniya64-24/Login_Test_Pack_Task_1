import os
import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


# Click element
def click(driver, by, value):
    element = wait_for_element(driver, by, value)
    element.click()


# Type text into input field
def type_text(driver, by, value, text):
    element = wait_for_element(driver, by, value)
    element.clear()
    element.send_keys(text)

# Wait for element to be present
def wait_for_element(driver, by, value, timeout=10):
    try:
        return WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located((by, value))
        )
    except TimeoutException:
        take_screenshot(driver, "timeout_error")
        raise


# Get text from element
def get_text(driver, by, value):
    element = wait_for_element(driver, by, value)
    return element.text


# Take screenshot on failure
def take_screenshot(driver, name):
    os.makedirs("reports/screenshots", exist_ok=True)
    driver.save_screenshot(f"reports/screenshots/{name}.png")