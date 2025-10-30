from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# 1. Launch Chrome browser
driver = webdriver.Chrome()

# 2. Open the demo checkbox page
driver.get("https://the-internet.herokuapp.com/checkboxes")

# 3. Locate all checkboxes (input elements of type checkbox)
checkboxes = driver.find_elements(By.CSS_SELECTOR, "input[type='checkbox']")

# 4. Loop through each checkbox
for i, cb in enumerate(checkboxes, start=1):
    cb.click()  # Click the checkbox (toggle its state)
    time.sleep(1)  # Wait just to see the click action
    
    # Print whether the checkbox is selected
    print(f"Checkbox {i} selected? -> {cb.is_selected()}")

# 5. Close the browser
driver.quit()
