"""Shared settings and helpers for the OpsInventory Selenium scripts."""
import os

import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

GRID_URL = os.getenv("GRID_URL", "http://localhost:4444")
BASE_URL = os.getenv("BASE_URL", "http://app:5000")
API_URL = os.getenv("API_URL", "http://localhost:5000")
USERNAME = "admin"
PASSWORD = "s3cret"


def make_driver():
    """Open a new Chrome session on Selenium Grid."""
    opts = webdriver.ChromeOptions()
    opts.add_argument("--window-size=1280,900")
    driver = webdriver.Remote(command_executor=GRID_URL, options=opts)
    driver.set_page_load_timeout(30)
    return driver


def reset_data():
    """Restore seed inventory through the REST API."""
    response = requests.post(f"{API_URL}/api/reset", timeout=5)
    response.raise_for_status()
    return response.json()


def login(driver, username=USERNAME, password=PASSWORD):
    """Sign in and wait for the inventory page."""
    driver.get(f"{BASE_URL}/login")
    driver.find_element(By.ID, "username").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-btn").click()
    WebDriverWait(driver, 10).until(EC.title_contains("Inventory"))
