from selenium import webdriver
import os

# 1. Launch Chrome
driver = webdriver.Chrome()
driver.get("https://www.google.com")

# 2. Make sure "screenshots" folder exists
if not os.path.exists("screenshots"):
    os.makedirs("screenshots")

# 3. Save screenshot with proper path + extension
screenshot_path = os.path.join("screenshots", "google.png")
driver.save_screenshot(screenshot_path)

print(f"Screenshot saved at: {screenshot_path}")

# 4. Close browser
driver.quit()
