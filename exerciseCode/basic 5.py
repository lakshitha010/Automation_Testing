from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Launch browser
driver = webdriver.Chrome()
driver.get("https://www.instagram.com/")

# Step 1: Implicit wait for general element loading
driver.implicitly_wait(5)

# Step 2: Wait for username field
username = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.NAME, "username"))
)
username.send_keys("test_user")

# Step 3: Wait for password field
password = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.NAME, "password"))
)
password.send_keys("test_password")

# Step 4: Wait for login button to be clickable
login_btn = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']"))
)

# Step 5: Validate and click
assert login_btn.is_displayed()
print("✅ Login button is clickable now")
login_btn.click()

time.sleep(5)
driver.quit()
