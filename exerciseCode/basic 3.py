from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Open Chrome
driver = webdriver.Chrome()

# Step 1: Go to Google
driver.get("https://duckduckgo.com")

# Step 2: Locate search input (name='q')
input_el = driver.find_element(By.NAME, "q")

# Step 3: Clear any pre-filled text
input_el.clear()

# Step 4: Type 'selenium testing'
input_el.send_keys("selenium testing")

# Step 5: Submit the form (press Enter)
input_el.submit()

# Wait for results to load
time.sleep(20)

# Step 6: Assert result
assert "selenium testing" in driver.page_source
print("✅ Test Passed: 'selenium testing' found in results")
time.sleep(30)
# Close browser
driver.quit()
