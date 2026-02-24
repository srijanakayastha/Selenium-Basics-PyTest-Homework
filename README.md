# Selenium-Basics-PyTest-Homework

## Project Overview
This repository contains Selenium automation scripts for testing web applications, including login automation, product verification, parameterized testing, and user registration automation.

---

## Task 1: Web Automation with Selenium

**Website:** [Sauce Demo](https://www.saucedemo.com/)

### Login Automation
Automates the login process using the following credentials:

- **Username:** `standard_user`
- **Password:** `secret_sauce`

**Steps:**
1. Navigate to [https://www.saucedemo.com/](https://www.saucedemo.com/)
2. Locate and interact with the login form
3. Enter the username and password
4. Click the **Login** button
5. Verify successful login by checking the presence of the products page elements

### Product Verification
After login, verify the presence of a specific product:

- **Product Name:** "Sauce Labs Backpack"

**Steps:**
1. Locate the product on the page
2. Assert that the product name is displayed

---

## Task 2: Parameterization and Fixtures
Enhance the login script using:

- **Parameterization:** Test multiple usernames available on [Sauce Demo](https://www.saucedemo.com/)
- **Pytest Fixtures:** Create a driver fixture to initialize and quit the browser automatically

---

## Task 3: Register User Automation

**Website:** [Automation Exercise](http://automationexercise.com)

**Steps:**

1. Launch browser and navigate to the website
2. Verify that the home page is visible
3. Click on **Signup / Login** button
4. Verify **'New User Signup!'** is visible
5. Enter name and email, then click **Signup**
6. Verify **'ENTER ACCOUNT INFORMATION'** is visible
7. Fill details:
   - Title, Name, Email, Password, Date of birth
   - Check **Sign up for newsletter** and **Receive special offers**
   - First name, Last name, Company, Address, Country, State, City, Zipcode, Mobile Number
8. Click **Create Account**
9. Verify **'ACCOUNT CREATED!'** is visible
10. Click **Continue** and verify **'Logged in as username'**
11. Delete account and verify **'ACCOUNT DELETED!'**

---

## Notes
- All scripts are written in **Python** using **Selenium** and **Pytest**.
- Browser drivers must be installed and available in PATH.
- Parameterized tests allow easy testing of multiple credentials.

---
