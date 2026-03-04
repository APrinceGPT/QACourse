# 🚀 Phase 5: Advanced Testing Techniques

Welcome to Phase 5! Master advanced automation patterns, frameworks, and professional testing practices.

## 📚 What You'll Learn (Weeks 9-10)

### Week 9: Advanced Testing Patterns
- **Data-Driven Testing:** Parameterized tests with multiple datasets
- **Pytest Framework:** Professional Python testing
- **Test Fixtures:** Setup and teardown
- **Parametrization:** Running same test with different data
- **Markers & Tags:** Organizing and filtering tests
- **Parallel Execution:** pytest-xdist for speed
- **Allure Reports:** Beautiful test reports
- **Screenshots & Videos:** Evidence capture
- **API Testing:** RESTful API automation
- **Database Testing:** SQL validation

### Week 10: Optimization & Best Practices
- **Cross-Browser Testing:** Chrome, Firefox, Edge, Safari
- **Headless Execution:** Faster test runs
- **Test Data Management:** External files (JSON, YAML, Excel)
- **Configuration Management:** Environment-specific configs
- **Logging & Debugging:** Better troubleshooting
- **Performance Testing Basics:** Response time tracking
- **Docker for Testing:** Containerized test execution
- **Code Quality:** Linting, formatting, best practices

## 🗂️ Folder Structure

```
phase5-advanced/
├── README.md (You are here!)
├── data-driven-testing/
│   ├── test_data_driven_pytest.py
│   ├── test_data_driven_robot.robot
│   ├── data/
│   │   ├── test_data.json
│   │   ├── test_data.yaml
│   │   └── test_data.xlsx
│   └── README.md
├── pytest-framework/
│   ├── conftest.py
│   ├── pytest.ini
│   ├── tests/
│   │   ├── test_login.py
│   │   ├── test_api.py
│   │   └── test_database.py
│   ├── pages/
│   ├── utils/
│   └── README.md
├── parallel-execution/
│   ├── pytest_parallel.py
│   ├── robot_parallel.sh
│   └── README.md
├── api-testing/
│   ├── test_rest_api.py
│   ├── test_graphql_api.py
│   └── README.md
├── cross-browser/
│   ├── test_multi_browser.py
│   ├── browsers_config.json
│   └── README.md
└── project-multi-browser/
    ├── Complete hybrid testing framework
    └── README.md
```

## 🎯 Learning Path

### Week 9 Tasks:
1. **Day 1-2:** Pytest framework fundamentals
2. **Day 3:** Data-driven testing with pytest
3. **Day 4:** Allure reports integration
4. **Day 5:** API testing with requests
5. **Day 6:** Database testing
6. **Day 7:** Practice and mini-project

### Week 10 Tasks:
1. **Day 1-2:** Cross-browser testing setup
2. **Day 3:** Parallel test execution
3. **Day 4:** Test data management
4. **Day 5:** Configuration management
5. **Day 6-7:** Build complete advanced framework

## 🏆 Project: Multi-Browser Test Framework

Build an advanced, production-ready framework:
- Pytest-based test execution
- Data-driven tests from Excel/JSON
- Cross-browser support (Chrome, Firefox, Edge)
- Parallel execution
- Beautiful Allure reports
- API + UI hybrid tests
- Database validation
- Screenshot/video on failure
- Comprehensive logging
- Docker-ready execution

## ✅ Success Criteria

By the end of Phase 5, you should be able to:

- [ ] Use Pytest framework effectively
- [ ] Implement data-driven testing
- [ ] Create parametrized tests
- [ ] Generate Allure reports
- [ ] Run tests in parallel
- [ ] Perform API testing
- [ ] Execute cross-browser tests
- [ ] Manage test data externally
- [ ] Configure different environments
- [ ] Build production-grade frameworks

## 💡 Key Concepts

### Pytest Framework

```python
# conftest.py - Shared fixtures
import pytest
from selenium import webdriver

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

# test_login.py
def test_login(driver):
    driver.get("https://example.com")
    # test code here
    assert "Welcome" in driver.page_source
```

### Data-Driven Testing

```python
import pytest

@pytest.mark.parametrize("username,password,expected", [
    ("valid_user", "valid_pass", "Welcome"),
    ("invalid_user", "wrong_pass", "Error"),
    ("", "", "Required"),
])
def test_login(driver, username, password, expected):
    # Test with multiple data sets
    pass
```

### Parallel Execution

```powershell
# Run tests in parallel with pytest-xdist
pytest -n 4  # 4 parallel processes

# Robot Framework with Pabot
pabot --processes 4 tests/
```

### Allure Reports

```python
import allure

@allure.feature('Login')
@allure.story('User Authentication')
@allure.severity(allure.severity_level.CRITICAL)
def test_login():
    with allure.step('Open login page'):
        # code here
    with allure.step('Enter credentials'):
        # code here
    with allure.step('Click login button'):
        # code here
```

## 🛠️ Tools & Packages

### Install Required Packages:

```powershell
pip install pytest
pip install pytest-html
pip install pytest-xdist  # Parallel execution
pip install allure-pytest  # Beautiful reports
pip install requests  # API testing
pip install pymysql  # Database testing
pip install openpyxl  # Excel data
pip install pyyaml  # YAML config
pip install python-dotenv  # Environment variables
```

### Pytest Plugins:
- **pytest-xdist:** Parallel test execution
- **pytest-html:** HTML reports
- **pytest-bdd:** Behavior-Driven Development
- **pytest-timeout:** Timeout for long tests
- **pytest-rerunfailures:** Retry flaky tests
- **allure-pytest:** Rich test reports

## 📖 Running Tests

```powershell
# Basic pytest run
pytest tests/

# With markers
pytest -m smoke
pytest -m "not slow"

# Parallel execution
pytest -n auto  # Auto-detect CPU cores
pytest -n 4     # 4 parallel workers

# With Allure reports
pytest --alluredir=results
allure serve results

# With HTML report
pytest --html=report.html --self-contained-html

# Specific browser
pytest --browser=firefox

# Different environment
pytest --env=staging
```

## 🎓 pytest.ini Configuration

```ini
[pytest]
addopts = -v --tb=short --strict-markers
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
markers =
    smoke: Quick smoke tests
    regression: Full regression suite
    api: API tests
    ui: UI tests
    slow: Slow running tests
    critical: Critical functionality
```

## 🎨 Cross-Browser Testing

```python
import pytest

@pytest.fixture(params=["chrome", "firefox", "edge"])
def driver(request):
    browser = request.param
    if browser == "chrome":
        driver = webdriver.Chrome()
    elif browser == "firefox":
        driver = webdriver.Firefox()
    elif browser == "edge":
        driver = webdriver.Edge()
    
    driver.maximize_window()
    yield driver
    driver.quit()
```

## 📊 API Testing Example

```python
import requests
import pytest

def test_get_users():
    response = requests.get("https://api.example.com/users")
    assert response.status_code == 200
    assert len(response.json()) > 0

@pytest.mark.parametrize("user_id", [1, 2, 3])
def test_get_user_by_id(user_id):
    response = requests.get(f"https://api.example.com/users/{user_id}")
    assert response.status_code == 200
    assert response.json()["id"] == user_id
```

## 🎯 What's Next?

After Phase 5:
- ✅ You'll build enterprise-level frameworks
- ✅ You'll optimize test execution for speed
- ✅ You'll create comprehensive test strategies
- ✅ You'll be ready for capstone projects (Phase 6)

**Ready to go pro?** Start with `pytest-framework/`! 🚀
