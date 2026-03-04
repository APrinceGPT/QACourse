from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time

def test_setup():
    # Setup Chrome driver
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    
    # Open Google
    driver.get("https://www.google.com")
    
    print("✅ SUCCESS! Your browser opened Google!")
    print(f"✅ Page title: {driver.title}")
    
    # Wait 3 seconds so you can see it
    time.sleep(3)
    
    # Close browser
    driver.quit()
    
    print("✅ Test completed! You're ready to start learning!")

if __name__ == "__main__":
    test_setup()