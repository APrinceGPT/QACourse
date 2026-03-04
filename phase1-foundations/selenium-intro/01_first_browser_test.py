"""
🌐 Your First Browser Automation!

This script will open a Chrome browser and navigate to Google.
Watch the magic happen!

Run: python 01_first_browser_test.py
"""

# Import required libraries
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time

print("=" * 60)
print("🌐 Your First Browser Automation with Selenium!")
print("=" * 60)

# ============================================
# STEP 1: Setup WebDriver
# ============================================

print("\n📦 Step 1: Setting up Chrome WebDriver...")

# webdriver-manager automatically downloads the correct ChromeDriver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

print("✅ WebDriver initialized successfully!")

# ============================================
# STEP 2: Open a Website
# ============================================

print("\n🌐 Step 2: Opening Google...")

# Navigate to a URL
driver.get("https://www.google.com")

print(f"✅ Opened: {driver.current_url}")
print(f"✅ Page title: {driver.title}")

# Wait so you can see it
time.sleep(2)

# ============================================
# STEP 3: Get Page Information
# ============================================

print("\n📊 Step 3: Getting page information...")

# Window size
size = driver.get_window_size()
print(f"Window size: {size['width']}x{size['height']}")

# Current URL
print(f"Current URL: {driver.current_url}")

# Page title
print(f"Page title: {driver.title}")

# Page source length (HTML)
page_source_length = len(driver.page_source)
print(f"Page source length: {page_source_length} characters")

# ============================================
# STEP 4: Maximize Window
# ============================================

print("\n📏 Step 4: Maximizing browser window...")
driver.maximize_window()
print("✅ Window maximized!")

time.sleep(2)

# ============================================
# STEP 5: Navigate to Another Page
# ============================================

print("\n🔄 Step 5: Navigating to another site...")

driver.get("https://www.wikipedia.org")
print(f"✅ Opened: {driver.current_url}")
print(f"✅ Page title: {driver.title}")

time.sleep(2)

# ============================================
# STEP 6: Browser Navigation
# ============================================

print("\n⬅️  Step 6: Testing browser navigation...")

# Go back
print("Going back...")
driver.back()
time.sleep(1)
print(f"Current URL: {driver.current_url}")

# Go forward
print("Going forward...")
driver.forward()
time.sleep(1)
print(f"Current URL: {driver.current_url}")

# Refresh
print("Refreshing page...")
driver.refresh()
time.sleep(1)
print("✅ Page refreshed!")

# ============================================
# STEP 7: Visit Multiple Sites
# ============================================

print("\n🌍 Step 7: Visiting multiple websites...")

websites = [
    ("https://www.python.org", "Python"),
    ("https://www.selenium.dev", "Selenium"),
    ("https://github.com", "GitHub")
]

for url, name in websites:
    print(f"  Opening {name}...")
    driver.get(url)
    print(f"    ✅ {driver.title}")
    time.sleep(1.5)

# ============================================
# STEP 8: Browser Properties
# ============================================

print("\n🔧 Step 8: Exploring browser properties...")

# Get browser name
capabilities = driver.capabilities
browser_name = capabilities.get('browserName', 'Unknown')
browser_version = capabilities.get('browserVersion', 'Unknown')

print(f"Browser: {browser_name}")
print(f"Version: {browser_version}")

# Window position
position = driver.get_window_position()
print(f"Window position: x={position['x']}, y={position['y']}")

# ============================================
# STEP 9: Take Screenshot
# ============================================

print("\n📸 Step 9: Taking a screenshot...")

# Take screenshot
screenshot_name = "first_test_screenshot.png"
driver.save_screenshot(screenshot_name)
print(f"✅ Screenshot saved as: {screenshot_name}")

# ============================================
# STEP 10: Close Browser
# ============================================

print("\n🔚 Step 10: Closing browser...")

# Wait a moment
time.sleep(2)

# Close browser
driver.quit()
print("✅ Browser closed!")

# ============================================
# COMPLETION
# ============================================

print("\n" + "=" * 60)
print("🎉 CONGRATULATIONS!")
print("You just automated your first browser session!")
print("=" * 60)

print("\n📝 What you learned:")
print("✅ Set up Chrome WebDriver")
print("✅ Open websites")
print("✅ Get page information (title, URL)")
print("✅ Navigate back, forward, refresh")
print("✅ Maximize window")
print("✅ Take screenshots")
print("✅ Close browser properly")

print("\n💡 Key Concepts:")
print("• driver.get(url) - Opens a URL")
print("• driver.title - Gets page title")
print("• driver.current_url - Gets current URL")
print("• driver.back() - Goes back")
print("• driver.forward() - Goes forward")
print("• driver.refresh() - Refreshes page")
print("• driver.quit() - Closes browser")

print("\n🎯 CHALLENGE:")
print("1. Modify the script to visit your favorite websites")
print("2. Add more print statements to display page info")
print("3. Take screenshots of different pages")
print("4. Try changing the wait times (time.sleep)")
print("5. Add comments explaining what each line does")

print("\n⚠️  IMPORTANT NOTES:")
print("• Always use driver.quit() to close browser properly")
print("• time.sleep() is for learning - we'll use better waits later")
print("• WebDriver Manager handles ChromeDriver automatically")
print("• Keep Chrome updated to avoid issues")

print("\n➡️  Next: Run 02_element_locators.py")
print("    Learn to find and interact with elements!")
