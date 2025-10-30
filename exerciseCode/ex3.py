from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Launch browser
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://the-internet.herokuapp.com/dropdown")

# Wait for dropdown to be visible
dropdown_element = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.ID, "dropdown"))
)

# Wrap with Select
dropdown = Select(dropdown_element)

# Print all available options
print("Available options:")
for option in dropdown.options:
    print("-", option.text)

# Select Option 2
dropdown.select_by_visible_text("Option 2")

# Print the selected option clearly
selected_option = dropdown.first_selected_option.text
print("\nSelected option below:")
print(selected_option)

# Keep browser open briefly
time.sleep(3)
driver.quit()
