"""
🎯 PROJECT: Google Search Bot

Your first complete automation project!
This bot automatically searches Google and displays results.

Run: python google_search_bot.py
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
from datetime import datetime

# ============================================
# CONFIGURATION
# ============================================

SEARCH_QUERIES = [
    "Selenium WebDriver tutorial",
    "Python automation testing",
    "QA Engineer career path"
]

WAIT_TIME = 2  # seconds between actions

# ============================================
# FUNCTION: Setup WebDriver
# ============================================

def setup_driver():
    """Initialize and configure Chrome WebDriver"""
    print("🔧 Setting up Chrome WebDriver...")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    driver.implicitly_wait(10)  # Wait up to 10 seconds for elements
    print("✅ WebDriver ready!\n")
    return driver

# ============================================
# FUNCTION: Perform Google Search
# ============================================

def perform_search(driver, query):
    """
    Perform a Google search
    
    Args:
        driver: WebDriver instance
        query: Search term
    
    Returns:
        bool: Success status
    """
    try:
        print(f"🔍 Searching for: '{query}'")
        
        # Navigate to Google
        driver.get("https://www.google.com")
        time.sleep(WAIT_TIME)
        
        # Find search box (name='q' is Google's search input)
        search_box = driver.find_element(By.NAME, "q")
        
        # Clear any existing text
        search_box.clear()
        
        # Type search query
        search_box.send_keys(query)
        print(f"   ✅ Typed: {query}")
        
        # Submit search (press Enter)
        search_box.send_keys(Keys.RETURN)
        print(f"   ✅ Search submitted")
        
        # Wait for results to load
        time.sleep(WAIT_TIME)
        
        # Get page title
        page_title = driver.title
        print(f"   ✅ Page title: {page_title}")
        
        return True
        
    except Exception as e:
        print(f"   ❌ Error during search: {e}")
        return False

# ============================================
# FUNCTION: Get Search Results Count
# ============================================

def get_results_count(driver):
    """
    Get the number of search results displayed
    
    Args:
        driver: WebDriver instance
    
    Returns:
        str: Results count or error message
    """
    try:
        # Look for result stats div
        result_stats = driver.find_element(By.ID, "result-stats")
        stats_text = result_stats.text
        print(f"   📊 Results: {stats_text}")
        return stats_text
    except:
        try:
            # Alternative: count result divs
            results = driver.find_elements(By.CSS_SELECTOR, "div.g")
            count = len(results)
            print(f"   📊 Found {count} results on this page")
            return f"{count} results on page"
        except Exception as e:
            print(f"   ⚠️  Could not get results count: {e}")
            return "Unknown"

# ============================================
# FUNCTION: Get Top Results
# ============================================

def get_top_results(driver, num_results=3):
    """
    Get titles and URLs of top search results
    
    Args:
        driver: WebDriver instance
        num_results: Number of results to retrieve
    
    Returns:
        list: List of dictionaries with title and URL
    """
    try:
        print(f"   📋 Fetching top {num_results} results...")
        
        # Find all result headings (h3 tags in search results)
        result_elements = driver.find_elements(By.CSS_SELECTOR, "h3")
        
        results = []
        for i, element in enumerate(result_elements[:num_results]):
            try:
                title = element.text
                # Get parent link
                link = element.find_element(By.XPATH, "./ancestor::a")
                url = link.get_attribute("href")
                
                results.append({
                    "position": i + 1,
                    "title": title,
                    "url": url
                })
                
                print(f"      {i+1}. {title}")
                print(f"         URL: {url}")
                
            except Exception as e:
                continue
        
        return results
        
    except Exception as e:
        print(f"   ❌ Error getting results: {e}")
        return []

# ============================================
# FUNCTION: Take Screenshot
# ============================================

def take_screenshot(driver, name="screenshot"):
    """
    Take a screenshot with timestamp
    
    Args:
        driver: WebDriver instance
        name: Base name for screenshot file
    """
    try:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{name}_{timestamp}.png"
        driver.save_screenshot(filename)
        print(f"   📸 Screenshot saved: {filename}")
        return filename
    except Exception as e:
        print(f"   ❌ Screenshot failed: {e}")
        return None

# ============================================
# FUNCTION: Click First Result
# ============================================

def click_first_result(driver):
    """
    Click on the first search result
    
    Args:
        driver: WebDriver instance
    
    Returns:
        bool: Success status
    """
    try:
        print("   🖱️  Clicking first result...")
        
        # Find first result heading
        first_result = driver.find_element(By.CSS_SELECTOR, "h3")
        first_result.click()
        
        time.sleep(WAIT_TIME)
        
        print(f"   ✅ Opened: {driver.title}")
        return True
        
    except Exception as e:
        print(f"   ❌ Error clicking result: {e}")
        return False

# ============================================
# MAIN PROGRAM
# ============================================

def main():
    """Main program execution"""
    
    print("=" * 70)
    print("🎯 GOOGLE SEARCH BOT")
    print("=" * 70)
    print()
    
    # Track statistics
    start_time = datetime.now()
    successful_searches = 0
    failed_searches = 0
    
    # Setup driver
    driver = setup_driver()
    
    try:
        # Perform searches
        for i, query in enumerate(SEARCH_QUERIES, 1):
            print(f"\n{'='*70}")
            print(f"SEARCH {i}/{len(SEARCH_QUERIES)}")
            print(f"{'='*70}\n")
            
            # Perform search
            if perform_search(driver, query):
                successful_searches += 1
                
                # Get results count
                get_results_count(driver)
                
                # Get top results
                results = get_top_results(driver, num_results=5)
                
                # Take screenshot
                take_screenshot(driver, f"search_{i}")
                
                # Small delay between searches
                time.sleep(1)
                
            else:
                failed_searches += 1
            
            print()
        
        # ============================================
        # FINAL REPORT
        # ============================================
        
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()
        
        print("\n" + "=" * 70)
        print("📊 SEARCH BOT REPORT")
        print("=" * 70)
        print(f"🕐 Started: {start_time.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"🕐 Ended: {end_time.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"⏱️  Duration: {duration:.2f} seconds")
        print(f"\n📈 Statistics:")
        print(f"   Total searches: {len(SEARCH_QUERIES)}")
        print(f"   ✅ Successful: {successful_searches}")
        print(f"   ❌ Failed: {failed_searches}")
        print(f"   📊 Success rate: {(successful_searches/len(SEARCH_QUERIES)*100):.1f}%")
        
        if successful_searches == len(SEARCH_QUERIES):
            print(f"\n🎉 ALL SEARCHES COMPLETED SUCCESSFULLY!")
        else:
            print(f"\n⚠️  Some searches failed. Review errors above.")
        
        print("=" * 70)
        
    except Exception as e:
        print(f"\n❌ CRITICAL ERROR: {e}")
        
    finally:
        # Always close browser
        print("\n🔚 Closing browser...")
        time.sleep(2)
        driver.quit()
        print("✅ Browser closed!")
    
    print("\n" + "=" * 70)
    print("🎉 GOOGLE SEARCH BOT COMPLETED!")
    print("=" * 70)
    
    print("\n💡 What you accomplished:")
    print("   ✅ Automated Google searches")
    print("   ✅ Retrieved search results")
    print("   ✅ Took screenshots as evidence")
    print("   ✅ Generated a detailed report")
    print("   ✅ Built a complete automation tool!")
    
    print("\n🎯 Next steps:")
    print("   1. Modify SEARCH_QUERIES to search for different terms")
    print("   2. Try clicking on search results")
    print("   3. Save results to a text file")
    print("   4. Run the advanced version: test_google_search.py")
    print("   5. Build your own search bot for another website!")
    
    print("\n🌟 CONGRATULATIONS! You're now an automation engineer!")
    print()

# ============================================
# RUN THE PROGRAM
# ============================================

if __name__ == "__main__":
    main()
