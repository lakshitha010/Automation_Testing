from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/dropdown")

# Locate dropdown
dropdown = Select(driver.find_element(By.ID, "dropdown"))

# ✅ Correct way: select Option 2
dropdown.select_by_value("2")
# OR: dropdown.select_by_visible_text("Option 2")
# OR: dropdown.select_by_index(2)  # index is 0-based, 0 = placeholder

# Print selected option
print("Selected:", dropdown.first_selected_option.text)

time.sleep(10)
driver.quit()
