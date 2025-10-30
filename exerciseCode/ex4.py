from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/checkboxes")
driver.maximize_window()

# Wait until checkboxes are visible
checkboxes = WebDriverWait(driver, 10).until(
    EC.visibility_of_all_elements_located((By.CSS_SELECTOR, "input[type='checkbox']"))
)

# Check each checkbox if not already checked and print state
for idx, cb in enumerate(checkboxes, start=1):
    if not cb.is_selected():
        cb.click()
    print(f"Checkbox {idx} checked:", cb.is_selected())

# Optional: keep browser open briefly
time.sleep(3)
driver.quit()
