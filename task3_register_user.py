from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException
import random
import time

# ------------------------
# Setup
# ------------------------
driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 15)

# ------------------------
# Open website
# ------------------------
driver.get("http://automationexercise.com")
wait.until(EC.visibility_of_element_located((By.XPATH, "//img[@alt='Website for automation practice']")))

# ------------------------
# Handle cookie consent if present
# ------------------------
try:
    consent_btn = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(.,'Consent') or contains(.,'Accept')]"))
    )
    consent_btn.click()
    print("Consent accepted")
except TimeoutException:
    print("No consent popup appeared")

# ------------------------
# Helper function to safely click
# ------------------------
def click_retry(locator, max_attempts=5):
    for attempt in range(max_attempts):
        try:
            wait.until(EC.element_to_be_clickable(locator)).click()
            return True
        except ElementClickInterceptedException:
            time.sleep(1)  # wait 1 second and retry
    raise Exception(f"Failed to click element {locator} after {max_attempts} attempts")

# ------------------------
# Click 'Signup / Login'
# ------------------------
click_retry((By.XPATH, "//a[contains(text(),'Signup / Login')]"))

# Verify 'New User Signup!' visible
wait.until(EC.visibility_of_element_located((By.XPATH, "//h2[contains(text(),'New User Signup!')]")))

# ------------------------
# Enter name and random email
# ------------------------
name = "TestUser"
email = f"testuser{random.randint(1000,9999)}@mail.com"
wait.until(EC.visibility_of_element_located((By.NAME, "name"))).send_keys(name)
wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@data-qa='signup-email']"))).send_keys(email)

# Click 'Signup'
click_retry((By.XPATH, "//button[@data-qa='signup-button']"))

# ------------------------
# Fill account information
# ------------------------
wait.until(EC.visibility_of_element_located((By.XPATH, "//b[contains(text(),'Enter Account Information')]")))

driver.find_element(By.ID, "id_gender1").click()
driver.find_element(By.ID, "password").send_keys("Test@123")
Select(driver.find_element(By.ID, "days")).select_by_value("10")
Select(driver.find_element(By.ID, "months")).select_by_value("5")
Select(driver.find_element(By.ID, "years")).select_by_value("1995")
driver.find_element(By.ID, "newsletter").click()
driver.find_element(By.ID, "optin").click()

# Fill address
driver.find_element(By.ID, "first_name").send_keys("Test")
driver.find_element(By.ID, "last_name").send_keys("User")
driver.find_element(By.ID, "company").send_keys("TestCompany")
driver.find_element(By.ID, "address1").send_keys("Street 1")
driver.find_element(By.ID, "address2").send_keys("Area 51")
Select(driver.find_element(By.ID, "country")).select_by_visible_text("India")
driver.find_element(By.ID, "state").send_keys("StateX")
driver.find_element(By.ID, "city").send_keys("CityY")
driver.find_element(By.ID, "zipcode").send_keys("123456")
driver.find_element(By.ID, "mobile_number").send_keys("9999999999")

# Click 'Create Account'
click_retry((By.XPATH, "//button[@data-qa='create-account']"))

# Verify 'ACCOUNT CREATED!'
wait.until(EC.visibility_of_element_located((By.XPATH, "//b[contains(text(),'Account Created!')]")))

# Click 'Continue'
click_retry((By.XPATH, "//a[@data-qa='continue-button']"))

# Verify 'Logged in as username'
wait.until(EC.visibility_of_element_located((By.XPATH, "//a[contains(text(),'Logged in as')]")))

# Click 'Delete Account'
click_retry((By.XPATH, "//a[contains(text(),'Delete Account')]"))

# Verify 'ACCOUNT DELETED!' and click 'Continue'
wait.until(EC.visibility_of_element_located((By.XPATH, "//b[contains(text(),'Account Deleted!')]")))
click_retry((By.XPATH, "//a[@data-qa='continue-button']"))

# Close browser
time.sleep(2)
driver.quit()