"""
🔧 Functions - Reusable Code Blocks

Learn to create functions - the building blocks of automation!
Functions make your code organized, reusable, and maintainable.

Run: python 04_functions.py
"""

print("=" * 60)
print("🔧 Functions: Reusable Code Blocks")
print("=" * 60)

# ============================================
# BASIC FUNCTIONS
# ============================================

print("\n📦 BASIC FUNCTIONS")
print("-" * 40)

# Function without parameters
def greet():
    """A simple function that prints a greeting"""
    print("Hello, QA Engineer!")

# Call the function
greet()
greet()  # We can call it multiple times!

# Function with parameters
def greet_person(name):
    """Greet a specific person"""
    print(f"Hello, {name}! Welcome to automation testing!")

greet_person("Adrian")
greet_person("Sarah")

# Multiple parameters
def run_test(test_name, browser):
    """Run a test on specific browser"""
    print(f"Running '{test_name}' on {browser}...")

run_test("Login Test", "Chrome")
run_test("Checkout Test", "Firefox")

# ============================================
# RETURN VALUES
# ============================================

print("\n↩️  RETURN VALUES")
print("-" * 40)

# Function that returns a value
def calculate_pass_rate(passed, total):
    """Calculate test pass percentage"""
    if total == 0:
        return 0
    pass_rate = (passed / total) * 100
    return pass_rate

# Use the returned value
rate1 = calculate_pass_rate(85, 100)
rate2 = calculate_pass_rate(45, 50)

print(f"Pass rate 1: {rate1:.1f}%")
print(f"Pass rate 2: {rate2:.1f}%")

# Function with multiple returns
def evaluate_test_result(status, execution_time):
    """Evaluate if test result is acceptable"""
    if status != "Pass":
        return False, "Test failed"
    if execution_time > 5.0:
        return False, "Too slow"
    return True, "Test successful"

# Unpack multiple return values
is_ok, message = evaluate_test_result("Pass", 2.5)
print(f"Result: {is_ok}, Message: {message}")

is_ok, message = evaluate_test_result("Fail", 2.5)
print(f"Result: {is_ok}, Message: {message}")

# ============================================
# DEFAULT PARAMETERS
# ============================================

print("\n⚙️  DEFAULT PARAMETERS")
print("-" * 40)

def run_test_suite(suite_name, browser="Chrome", headless=False):
    """Run test suite with default browser"""
    mode = "headless" if headless else "headed"
    print(f"Running '{suite_name}' on {browser} ({mode} mode)")

# Using defaults
run_test_suite("Smoke Tests")

# Overriding defaults
run_test_suite("Regression Tests", browser="Firefox")
run_test_suite("API Tests", browser="Edge", headless=True)

# ============================================
# KEYWORD ARGUMENTS
# ============================================

print("\n🔑 KEYWORD ARGUMENTS")
print("-" * 40)

def create_test_user(username, email, role="tester", active=True):
    """Create a test user with specified attributes"""
    user = {
        "username": username,
        "email": email,
        "role": role,
        "active": active
    }
    return user

# Using keyword arguments (order doesn't matter!)
user1 = create_test_user(username="qa_user", email="qa@test.com")
user2 = create_test_user(email="admin@test.com", username="admin_user", role="admin")

print(f"User 1: {user1}")
print(f"User 2: {user2}")

# ============================================
# *ARGS - Variable Number of Arguments
# ============================================

print("\n📚 *ARGS - Variable Arguments")
print("-" * 40)

def calculate_total_time(*execution_times):
    """Calculate total execution time for any number of tests"""
    total = sum(execution_times)
    count = len(execution_times)
    average = total / count if count > 0 else 0
    return total, average

total, avg = calculate_total_time(1.2, 2.5, 1.8, 3.1)
print(f"Total time: {total}s, Average: {avg:.2f}s")

total, avg = calculate_total_time(1.5, 2.0, 1.8)
print(f"Total time: {total}s, Average: {avg:.2f}s")

# ============================================
# **KWARGS - Keyword Variable Arguments
# ============================================

print("\n🗂️  **KWARGS - Keyword Variable Arguments")
print("-" * 40)

def print_test_config(**config):
    """Print test configuration"""
    print("Test Configuration:")
    for key, value in config.items():
        print(f"  {key}: {value}")

print_test_config(browser="Chrome", headless=True, timeout=30)
print()
print_test_config(browser="Firefox", resolution="1920x1080", retries=3)

# ============================================
# LAMBDA FUNCTIONS - One-Line Functions
# ============================================

print("\n⚡ LAMBDA FUNCTIONS - Quick Anonymous Functions")
print("-" * 40)

# Regular function
def double(x):
    return x * 2

# Lambda equivalent
double_lambda = lambda x: x * 2

print(f"Regular: {double(5)}")
print(f"Lambda: {double_lambda(5)}")

# Lambda with multiple parameters
calculate_percentage = lambda value, total: (value / total) * 100
pass_rate = calculate_percentage(85, 100)
print(f"Pass rate: {pass_rate}%")

# Using lambda with sorted()
test_results = [
    {"name": "Test A", "time": 2.5},
    {"name": "Test B", "time": 1.2},
    {"name": "Test C", "time": 3.1},
]

sorted_by_time = sorted(test_results, key=lambda test: test["time"])
print(f"Tests sorted by time: {sorted_by_time}")

# ============================================
# DOCSTRINGS - Documenting Functions
# ============================================

print("\n📝 DOCSTRINGS - Document Your Functions")
print("-" * 40)

def validate_email(email):
    """
    Validate email format.
    
    Args:
        email (str): Email address to validate
    
    Returns:
        bool: True if valid, False otherwise
    
    Example:
        >>> validate_email("test@example.com")
        True
    """
    return "@" in email and "." in email

# Access docstring
print(f"Function documentation: {validate_email.__doc__}")
result = validate_email("qa@test.com")
print(f"Is valid: {result}")

# ============================================
# PRACTICAL EXAMPLES
# ============================================

print("\n" + "=" * 60)
print("🎯 PRACTICAL AUTOMATION FUNCTIONS")
print("=" * 60)

# 1. Test execution function
def execute_test(test_name, expected_result, actual_result):
    """Execute a test and return status"""
    is_passed = expected_result == actual_result
    status = "✅ PASS" if is_passed else "❌ FAIL"
    
    print(f"Test: {test_name}")
    print(f"  Expected: {expected_result}")
    print(f"  Actual: {actual_result}")
    print(f"  Status: {status}")
    
    return is_passed

# Use it
test1 = execute_test("Login Test", "Welcome", "Welcome")
test2 = execute_test("Invalid Login", "Error", "Success")

# 2. Wait function simulator
def wait_for_element(element_name, max_wait=5):
    """Simulate waiting for an element"""
    import time
    print(f"Waiting for '{element_name}' (max {max_wait}s)...")
    time.sleep(1)  # Simulate wait
    print(f"  ✅ '{element_name}' found!")
    return True

wait_for_element("Login Button")
wait_for_element("Submit Button", max_wait=10)

# 3. Data generator
def generate_test_data(prefix, count):
    """Generate test data"""
    test_data = []
    for i in range(1, count + 1):
        data = {
            "username": f"{prefix}_user_{i}",
            "email": f"{prefix}{i}@test.com",
            "password": f"Test@{i}234"
        }
        test_data.append(data)
    return test_data

test_users = generate_test_data("qa", 3)
print(f"\nGenerated test users:")
for user in test_users:
    print(f"  {user}")

# 4. Test reporter
def generate_test_report(test_results):
    """Generate formatted test report"""
    total = len(test_results)
    passed = sum(1 for test in test_results if test["status"] == "Pass")
    failed = total - passed
    pass_rate = (passed / total * 100) if total > 0 else 0
    
    print(f"\n{'=' * 60}")
    print(f"TEST EXECUTION REPORT")
    print(f"{'=' * 60}")
    print(f"Total Tests: {total}")
    print(f"Passed: {passed} ({pass_rate:.1f}%)")
    print(f"Failed: {failed}")
    
    return {
        "total": total,
        "passed": passed,
        "failed": failed,
        "pass_rate": pass_rate
    }

results = [
    {"name": "Test 1", "status": "Pass"},
    {"name": "Test 2", "status": "Pass"},
    {"name": "Test 3", "status": "Fail"},
    {"name": "Test 4", "status": "Pass"},
]

report = generate_test_report(results)

# 5. Reusable login function
def login_user(username, password, remember_me=False):
    """Simulate user login"""
    print(f"\n🔐 Logging in...")
    print(f"  Username: {username}")
    print(f"  Password: {'*' * len(password)}")
    print(f"  Remember me: {remember_me}")
    
    # Validate credentials (mock)
    if username and password:
        print(f"  ✅ Login successful!")
        return True
    else:
        print(f"  ❌ Login failed!")
        return False

login_user("qa_tester", "SecurePass123", remember_me=True)
login_user("", "password")

# ============================================
# NESTED FUNCTIONS
# ============================================

print("\n🪆 NESTED FUNCTIONS")
print("-" * 40)

def test_suite_runner(suite_name):
    """Run a test suite with helper functions"""
    
    def setup():
        """Setup before tests"""
        print(f"  📋 Setting up {suite_name}...")
    
    def teardown():
        """Cleanup after tests"""
        print(f"  🧹 Cleaning up {suite_name}...")
    
    def run_tests():
        """Run the actual tests"""
        print(f"  ▶️  Running {suite_name} tests...")
    
    # Execute test lifecycle
    setup()
    run_tests()
    teardown()

test_suite_runner("Login Tests")

# ============================================
# COMPLETION
# ============================================

print("\n" + "=" * 60)
print("🎉 Amazing! You've mastered functions!")
print("=" * 60)

print("\n📝 What you learned:")
print("✅ Creating and calling functions")
print("✅ Parameters and return values")
print("✅ Default parameters")
print("✅ *args and **kwargs")
print("✅ Lambda functions")
print("✅ Docstrings")
print("✅ Practical automation functions")

print("\n🎯 CHALLENGE:")
print("1. Create a function that validates a password (min 8 chars, has number)")
print("2. Create a function that generates random email addresses")
print("3. Create a function that calculates test execution efficiency")
print("4. Create a test reporter function with custom formatting")
print("5. Use all these functions together in a mini program")

print("\n➡️  Next: Run 05_lists_dictionaries.py")
