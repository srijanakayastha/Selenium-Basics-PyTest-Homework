import pytest
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://www.saucedemo.com/"
SUCCESS_USERS = [
    "standard_user",
    "problem_user",
    "performance_glitch_user",
    "error_user",
    "visual_user"
]

@pytest.mark.parametrize("user", SUCCESS_USERS)
def test_successful_login_and_product(user, selenium_driver):

    driver = selenium_driver
    wait = WebDriverWait(driver, 10)

    driver.get(URL)

    wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys(user)
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    # Verify Products page
    title = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "span.title"))
    )
    assert title.text == "Products"

    # Verify Backpack product
    backpack = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//div[text()='Sauce Labs Backpack']"))
    )
    assert backpack.text == "Sauce Labs Backpack"

    time.sleep(2)   # so you can see the page


# Locked user test

def test_locked_user(selenium_driver):

    driver = selenium_driver
    wait = WebDriverWait(driver, 10)

    driver.get(URL)

    wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys("locked_out_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    error = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "h3"))
    )

    assert "locked out" in error.text.lower()
    time.sleep(2)

