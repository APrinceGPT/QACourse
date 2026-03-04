# 🎯 Phase 2: Intermediate Selenium Skills

Welcome to Phase 2! Now that you've mastered the basics, it's time to level up your automation skills with professional techniques and design patterns.

## 📚 What You'll Learn (Weeks 3-4)

### Week 3: Advanced Selenium Techniques
- **Waits Strategies:** Implicit, Explicit, and Fluent waits
- **Handling Alerts:** JavaScript alerts, confirms, and prompts
- **Working with Frames/iFrames:** Switching between frames
- **Window Handling:** Multiple windows and tabs
- **Dropdowns & Select Elements:** Selecting options
- **Checkboxes & Radio Buttons:** Handling form elements
- **File Uploads:** Uploading files in automation
- **JavaScript Execution:** Running JavaScript commands
- **Mouse Actions:** Hover, drag-and-drop, right-click
- **Keyboard Actions:** Key combinations, special keys

### Week 4: Page Object Model (POM)
- **Design Pattern Concepts:** Why POM matters
- **Creating Page Classes:** Organizing locators and actions
- **Base Page Class:** Reusable page functionalities
- **Test Separation:** Tests vs Page Objects
- **Maintainability:** Easy updates when UI changes
- **Code Reusability:** DRY (Don't Repeat Yourself)
- **Real Project Structure:** Professional organization

## 🗂️ Folder Structure

```
phase2-intermediate/
├── README.md (You are here!)
├── advanced-selenium/
│   ├── 01_wait_strategies.py
│   ├── 02_alerts_popups.py
│   ├── 03_frames_windows.py
│   ├── 04_dropdowns_forms.py
│   ├── 05_mouse_keyboard_actions.py
│   ├── 06_javascript_executor.py
│   └── README.md
├── page-object-model/
│   ├── pages/
│   │   ├── base_page.py
│   │   ├── login_page.py
│   │   ├── home_page.py
│   │   └── __init__.py
│   ├── tests/
│   │   ├── test_login.py
│   │   ├── test_search.py
│   │   └── __init__.py
│   ├── config/
│   │   └── config.py
│   └── README.md
└── project-ecommerce-tests/
    ├── pages/
    ├── tests/
    ├── utils/
    ├── reports/
    └── README.md
```

## 🎯 Learning Path

### Week 3 Tasks:
1. **Day 1-2:** Wait strategies (Implicit, Explicit, Fluent)
2. **Day 3:** Handling alerts and popups
3. **Day 4:** Working with frames and windows
4. **Day 5:** Dropdowns, checkboxes, file uploads
5. **Day 6-7:** Mouse and keyboard actions, JavaScript execution

### Week 4 Tasks:
1. **Day 1-2:** Understanding POM concept and benefits
2. **Day 3-4:** Creating page classes and base page
3. **Day 5-6:** Refactoring tests to use POM
4. **Day 7:** Building complete framework

## 🏆 Project: E-commerce Test Automation

Build a complete test automation framework for an e-commerce site:
- Login/Logout functionality
- Product search and filtering
- Add to cart
- Checkout process
- User profile management
- Professional Page Object Model structure

## ✅ Success Criteria

By the end of Phase 2, you should be able to:

- [ ] Use appropriate wait strategies
- [ ] Handle JavaScript alerts and popups
- [ ] Work with frames and multiple windows
- [ ] Interact with all form elements
- [ ] Execute JavaScript in your tests
- [ ] Perform mouse and keyboard actions
- [ ] Understand and explain Page Object Model
- [ ] Create reusable page classes
- [ ] Build a maintainable test framework
- [ ] Write professional, clean automation code

## 💡 Key Concepts

### Wait Strategies
```python
# Implicit Wait (global)
driver.implicitly_wait(10)

# Explicit Wait (specific element)
wait = WebDriverWait(driver, 10)
element = wait.until(EC.element_to_be_clickable((By.ID, "submit")))

# Fluent Wait (with polling)
wait = WebDriverWait(driver, 10, poll_frequency=1)
```

### Page Object Model Structure
```
pages/
  ├── base_page.py        # Common functionality
  ├── login_page.py       # Login page objects
  └── home_page.py        # Home page objects
tests/
  ├── test_login.py       # Login tests
  └── test_navigation.py  # Navigation tests
```

## 🎓 Learning Tips

1. **Practice POM early:** It's a game-changer for maintainability
2. **Use explicit waits:** More reliable than implicit waits
3. **Keep page objects clean:** Only locators and actions, no assertions
4. **Test files separate:** Tests should be in different files from page objects
5. **Real-world practice:** Apply these patterns to real websites

## 🛠️ Tools You'll Use

- **Selenium WebDriver:** Advanced features
- **WebDriverWait:** Explicit waiting
- **Expected Conditions:** Pre-built wait conditions
- **ActionChains:** Complex interactions
- **Select Class:** Dropdown handling
- **JavascriptExecutor:** Running JavaScript

## 📖 Practice Websites

- **SauceDemo:** https://www.saucedemo.com (e-commerce practice site)
- **The Internet:** https://the-internet.herokuapp.com (various scenarios)
- **DemoQA:** https://demoqa.com (comprehensive practice elements)
- **Automation Exercise:** https://automationexercise.com (full e-commerce)

## 🚀 Getting Started

```powershell
# Navigate to advanced-selenium
cd phase2-intermediate\advanced-selenium

# Start with wait strategies
python 01_wait_strategies.py
```

## 🎯 What's Next?

After Phase 2:
- ✅ You'll write professional-quality test automation
- ✅ Your code will be maintainable and reusable
- ✅ You'll be ready for Robot Framework (Phase 3)
- ✅ You'll understand industry-standard design patterns

**Ready to become an intermediate automation engineer?** Start with `advanced-selenium/01_wait_strategies.py`! 🚀
