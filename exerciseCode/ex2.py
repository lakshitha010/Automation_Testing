from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.amazon.in/")
driver.maximize_window()

# Function to handle popups dynamically
def close_popup(xpath):
    try:
        popup = WebDriverWait(driver, 3).until(
            EC.element_to_be_clickable((By.XPATH, xpath))
        )
        driver.execute_script("arguments[0].click();", popup)
        print("Popup closed.")
    except:
        pass

# Close cookie consent if it appears
close_popup("//input[@id='sp-cc-accept']")

# Search for laptop
search_box = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "twotabsearchtextbox"))
)
search_box.send_keys("laptop")
search_box.send_keys(Keys.RETURN)

# After search, close “Continue Shopping” popup if it appears
close_popup("//input[@aria-label='Continue shopping']")

# Wait for product titles
products = WebDriverWait(driver, 10).until(
    EC.presence_of_all_elements_located(
        (By.CSS_SELECTOR, "span.a-size-medium.a-color-base.a-text-normal")
    )
)

# Print first 5 products
for idx, product in enumerate(products[:5], start=1):
    print(f"{idx}. {product.text}")

driver.quit()
