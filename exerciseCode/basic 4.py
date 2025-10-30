from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Open browser
driver = webdriver.Chrome()

# Step 1: Open W3Schools demo page
driver.get("https://www.w3schools.com/html/html_links.asp")

# Step 2: Locate the "Visit W3Schools.com!" link by XPath
btn = driver.find_element(By.XPATH, "//a[contains(text(),'Visit W3Schools.com!')]")

# Step 3: Get the href attribute
href = btn.get_attribute("href")
print("🔗 Link points to:", href)

# Step 4: Get the visible text
link_text = btn.text
print("📌 Link text is:", link_text)

# Step 5: Click the link
btn.click()

# Wait to observe navigation
time.sleep(5)

# Close browser
driver.quit()
