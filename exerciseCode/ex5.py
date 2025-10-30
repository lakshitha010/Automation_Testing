from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.google.com")

# Wait for Google logo to ensure page is loaded
WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "hplogo"))  # Google logo ID may vary by region
)

# Capture screenshot
driver.save_screenshot("google.png")
print("Screenshot saved as google.png!")

# Optional: keep browser open briefly
time.sleep(3)
driver.quit()
