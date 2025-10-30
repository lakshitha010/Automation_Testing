from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Start Chrome
driver = webdriver.Chrome()
driver.get("https://opensource-demo.orangehrmlive.com/")
driver.maximize_window()

# --- Wait for username field ---
wait = WebDriverWait(driver, 10)

username = wait.until(EC.presence_of_element_located((By.NAME, "username")))
username.send_keys("Admin")

password = wait.until(EC.presence_of_element_located((By.NAME, "password")))
password.send_keys("admin123")

login_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button.oxd-button")))
print("Login Button Text:", login_btn.text)

login_btn.click()

# --- Verification ---
time.sleep(5)
print("Page Title after login:", driver.title)

# Pause to view dashboard
time.sleep(10)

driver.quit()
