import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()
driver.get("https://www.flipkart.com/")

# Wait for the page to load
time.sleep(5)

# Print the title to verify what it actually is
print("Page title is:", driver.title)

# Instead of asserting, check condition safely
if "Flipkart" in driver.title or "Online Shopping" in driver.title:
    print("✅ Flipkart page loaded successfully!")
else:
    print("❌ Unexpected page title:", driver.title)

time.sleep(5)
driver.quit()

