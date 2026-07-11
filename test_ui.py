# We import pytest for testing framework
import pytest
# We import Selenium webdriver to control the browser
from selenium import webdriver
# We import Options to configure Chrome (like running headless)
from selenium.webdriver.chrome.options import Options

def test_homepage_title():
    # 1. SETUP: Configure Chrome to run without opening a visible window (Headless mode)
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # Runs Chrome in background without UI
    chrome_options.add_argument("--no-sandbox")  # Required for Linux/GitHub Actions environments
    chrome_options.add_argument("--disable-dev-shm-usage")  # Prevents memory errors in cloud

    # 2. INITIALIZE: Start the Chrome browser with our headless options
    driver = webdriver.Chrome(options=chrome_options)

    try:
        # 3. EXECUTE: Navigate to a public demo website
        driver.get("https://www.example.com")

        # 4. VERIFY: Check if the page title contains "Example Domain"
        # If it does, our UI test PASSES!
        assert "Example Domain" in driver.title

    finally:
        # 5. CLEANUP: Always close the browser after test finishes
        driver.quit()