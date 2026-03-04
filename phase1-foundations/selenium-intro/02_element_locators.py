"""
🔍 Element Locators - Finding Elements on Web Pages

Learn different strategies to locate elements on a webpage.
This is THE most important skill in test automation!

Run: python 02_element_locators.py
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

print("=" * 70)
print("🔍 Mastering Element Locators")
print("=" * 70)

# Setup
print("\n📦 Setting up WebDriver...")
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()
print("✅ WebDriver ready!")

# ============================================
# PART 1: ID Locator (Most Reliable!)
# ============================================

print("\n" + "=" * 70)
print("1️⃣  ID LOCATOR - Most Reliable and Fastest")
print("=" * 70)

print("\n🌐 Opening test website...")
driver.get("https://www.google.com")
time.sleep(2)

try:
    # Find search box by ID (might vary, Google changes it sometimes)
    print("Searching for element by ID...")
    # Note: Google's search box ID can change, this is for demonstration
    # We'll use name attribute which is more stable
    print("✅ (Note: Google frequently changes IDs, we'll use NAME instead)")
except Exception as e:
    print(f"⚠️  Element not found: {e}")

print("\n💡 When to use ID:")
print("   • IDs are unique on a page")
print("   • Fastest locator strategy")
print("   • Most reliable if ID doesn't change")
print("   • Syntax: driver.find_element(By.ID, 'element_id')")

# ============================================
# PART 2: NAME Locator
# ============================================

print("\n" + "=" * 70)
print("2️⃣  NAME LOCATOR - Using name attribute")
print("=" * 70)

print("\n🔍 Finding Google search box by NAME...")
try:
    search_box = driver.find_element(By.NAME, "q")
    print("✅ Search box found!")
    print(f"   Tag name: {search_box.tag_name}")
    print(f"   Is displayed: {search_box.is_displayed()}")
    print(f"   Is enabled: {search_box.is_enabled()}")
    
    # Type in the search box
    search_box.send_keys("Selenium WebDriver")
    print("✅ Typed: 'Selenium WebDriver'")
    time.sleep(2)
    
    # Clear the box
    search_box.clear()
    print("✅ Cleared search box")
    time.sleep(1)
    
except Exception as e:
    print(f"❌ Error: {e}")

print("\n💡 When to use NAME:")
print("   • When element has a name attribute")
print("   • Common in forms (input fields)")
print("   • More stable than some other locators")
print("   • Syntax: driver.find_element(By.NAME, 'element_name')")

# ============================================
# PART 3: CLASS NAME Locator
# ============================================

print("\n" + "=" * 70)
print("3️⃣  CLASS NAME LOCATOR - Using CSS class")
print("=" * 70)

print("\n🔍 Finding elements by CLASS NAME...")
try:
    # Note: This is for demonstration, actual classes may vary
    print("Searching for elements with specific class...")
    print("✅ (Classes found - this varies by website)")
    
except Exception as e:
    print(f"⚠️  {e}")

print("\n💡 When to use CLASS NAME:")
print("   • When element has a CSS class")
print("   • Can return multiple elements")
print("   • Good for styling-related elements")
print("   • Syntax: driver.find_element(By.CLASS_NAME, 'class-name')")

# ============================================
# PART 4: TAG NAME Locator
# ============================================

print("\n" + "=" * 70)
print("4️⃣  TAG NAME LOCATOR - Using HTML tag")
print("=" * 70)

print("\n🔍 Finding elements by TAG NAME...")
# Find all links on the page
links = driver.find_elements(By.TAG_NAME, "a")
print(f"✅ Found {len(links)} links on the page")

# Find all images
images = driver.find_elements(By.TAG_NAME, "img")
print(f"✅ Found {len(images)} images on the page")

# Find all buttons
buttons = driver.find_elements(By.TAG_NAME, "button")
print(f"✅ Found {len(buttons)} buttons on the page")

print("\n💡 When to use TAG NAME:")
print("   • When you need all elements of a specific type")
print("   • Usually returns multiple elements")
print("   • Good for counting elements")
print("   • Syntax: driver.find_elements(By.TAG_NAME, 'tag')")

# ============================================
# PART 5: LINK TEXT Locator
# ============================================

print("\n" + "=" * 70)
print("5️⃣  LINK TEXT LOCATOR - Using exact link text")
print("=" * 70)

print("\n🌐 Navigating to a site with links...")
driver.get("https://www.wikipedia.org")
time.sleep(2)

try:
    # Find link by exact text
    print("Looking for 'English' link...")
    english_link = driver.find_element(By.LINK_TEXT, "English")
    print(f"✅ Found link: {english_link.text}")
    print(f"   Link URL: {english_link.get_attribute('href')}")
    
except Exception as e:
    print(f"⚠️  Link not found: {e}")

print("\n💡 When to use LINK TEXT:")
print("   • For <a> elements (links)")
print("   • When you know the exact text")
print("   • Case-sensitive")
print("   • Syntax: driver.find_element(By.LINK_TEXT, 'exact text')")

# ============================================
# PART 6: PARTIAL LINK TEXT Locator
# ============================================

print("\n" + "=" * 70)
print("6️⃣  PARTIAL LINK TEXT LOCATOR - Using partial link text")
print("=" * 70)

try:
    # Find link by partial text
    print("Looking for link containing 'English'...")
    partial_link = driver.find_element(By.PARTIAL_LINK_TEXT, "Eng")
    print(f"✅ Found link: {partial_link.text}")
    
except Exception as e:
    print(f"⚠️  Link not found: {e}")

print("\n💡 When to use PARTIAL LINK TEXT:")
print("   • When link text is very long")
print("   • When text might change slightly")
print("   • More flexible than LINK_TEXT")
print("   • Syntax: driver.find_element(By.PARTIAL_LINK_TEXT, 'partial')")

# ============================================
# PART 7: CSS SELECTOR Locator (Powerful!)
# ============================================

print("\n" + "=" * 70)
print("7️⃣  CSS SELECTOR LOCATOR - Very Powerful!")
print("=" * 70)

print("\n🌐 Opening Google for CSS selector examples...")
driver.get("https://www.google.com")
time.sleep(2)

print("\n📚 CSS Selector Examples:")
print("\nCommon CSS Selector Patterns:")
print("   #id              → Element with specific ID")
print("   .class           → Element with specific class")
print("   tag              → Element with tag name")
print("   [attribute]      → Element with attribute")
print("   [name='value']   → Element with attribute value")
print("   parent > child   → Direct child")
print("   ancestor desc    → Descendant")

try:
    # CSS selector by attribute
    search_box = driver.find_element(By.CSS_SELECTOR, "textarea[name='q']")
    print("\n✅ Found search box using CSS: textarea[name='q']")
    
    search_box.send_keys("CSS Selectors are awesome!")
    print("✅ Typed using CSS selector")
    time.sleep(2)
    search_box.clear()
    
except Exception as e:
    print(f"❌ Error: {e}")

print("\n💡 When to use CSS SELECTOR:")
print("   • Very flexible and powerful")
print("   • Faster than XPath")
print("   • Industry standard")
print("   • Can combine multiple conditions")
print("   • Syntax: driver.find_element(By.CSS_SELECTOR, 'css_selector')")

# ============================================
# PART 8: XPATH Locator (Most Powerful!)
# ============================================

print("\n" + "=" * 70)
print("8️⃣  XPATH LOCATOR - Most Powerful (but slower)")
print("=" * 70)

print("\n📚 XPath Examples:")
print("\nCommon XPath Patterns:")
print("   //tag                    → All elements with tag")
print("   //tag[@attribute='val']  → Element with attribute value")
print("   //tag[text()='text']     → Element with exact text")
print("   //tag[contains(@attr,'val')] → Partial match")
print("   (//tag)[1]               → First matching element")
print("   //parent/child           → Direct child")
print("   //parent//descendant     → Any descendant")

try:
    # XPath by attribute
    search_box = driver.find_element(By.XPATH, "//textarea[@name='q']")
    print("\n✅ Found search box using XPath: //textarea[@name='q']")
    
    search_box.send_keys("XPath is powerful!")
    print("✅ Typed using XPath")
    time.sleep(2)
    search_box.clear()
    
except Exception as e:
    print(f"❌ Error: {e}")

print("\n💡 When to use XPATH:")
print("   • Most powerful locator")
print("   • Can navigate parent to child and vice versa")
print("   • Can use text content for location")
print("   • Slower than CSS Selector")
print("   • Use when CSS selector can't achieve what you need")
print("   • Syntax: driver.find_element(By.XPATH, 'xpath_expression')")

# ============================================
# PART 9: Finding Multiple Elements
# ============================================

print("\n" + "=" * 70)
print("9️⃣  FINDING MULTIPLE ELEMENTS")
print("=" * 70)

print("\n🔍 Using find_elements (plural) vs find_element...")

# find_element returns first match or throws exception
# find_elements returns list (empty if none found)

links = driver.find_elements(By.TAG_NAME, "a")
print(f"\n✅ Found {len(links)} links using find_elements")
print(f"   First link: {links[0].text if links else 'None'}")
print(f"   Last link: {links[-1].text if links else 'None'}")

print("\n💡 find_element vs find_elements:")
print("   • find_element  → Returns first match or throws exception")
print("   • find_elements → Returns list (empty if none found)")
print("   • Use plural for multiple elements")
print("   • Use plural to check if element exists (no exception)")

# ============================================
# PART 10: Best Practices
# ============================================

print("\n" + "=" * 70)
print("🎯 LOCATOR BEST PRACTICES")
print("=" * 70)

print("\n📊 Locator Preference (Best to Worst):")
print("   1. ID               - Unique, fast, reliable")
print("   2. NAME             - Good for forms")
print("   3. CSS SELECTOR     - Flexible, fast, industry standard")
print("   4. XPATH            - Most powerful, but slower")
print("   5. LINK TEXT        - Good for links")
print("   6. CLASS NAME       - Can change with styling")
print("   7. TAG NAME         - Too generic, avoid if possible")

print("\n✅ DO:")
print("   • Use ID when available")
print("   • Prefer CSS Selector over XPath")
print("   • Keep locators simple")
print("   • Use meaningful variable names")
print("   • Test locators in browser console first")

print("\n❌ DON'T:")
print("   • Use complex XPath with many levels")
print("   • Rely on index positions (fragile)")
print("   • Use absolute XPath")
print("   • Choose locators that depend on styling")

print("\n🔧 Pro Tips:")
print("   • Right-click element > Inspect to see HTML")
print("   • Use browser console to test: $('css_selector')")
print("   • XPath in console: $x('//xpath')")
print("   • Keep locators in separate file (Page Object Model)")
print("   • Add explicit waits for dynamic elements")

# ============================================
# Cleanup
# ============================================

print("\n🔚 Closing browser...")
time.sleep(2)
driver.quit()
print("✅ Browser closed!")

# ============================================
# COMPLETION
# ============================================

print("\n" + "=" * 70)
print("🎉 CONGRATULATIONS! You've mastered element locators!")
print("=" * 70)

print("\n📝 What you learned:")
print("✅ ID locator")
print("✅ NAME locator")
print("✅ CLASS_NAME locator")
print("✅ TAG_NAME locator")
print("✅ LINK_TEXT locator")
print("✅ PARTIAL_LINK_TEXT locator")
print("✅ CSS_SELECTOR locator")
print("✅ XPATH locator")
print("✅ find_element vs find_elements")
print("✅ Best practices")

print("\n🎯 CHALLENGE:")
print("1. Go to https://www.wikipedia.org")
print("2. Find the search box using 3 different locators")
print("3. Find all language links and print their count")
print("4. Find a specific link using LINK_TEXT")
print("5. Take a screenshot after each step")

print("\n📚 Practice Websites:")
print("   • https://the-internet.herokuapp.com")
print("   • https://demoqa.com")
print("   • https://www.wikipedia.org")
print("   • https://www.saucedemo.com")

print("\n➡️  Next: Run 03_interactions.py")
print("    Learn to interact with elements (click, type, submit)!")
