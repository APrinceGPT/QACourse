"""
📚 Variables and Data Types

Learn about different types of data Python can handle.
This is crucial for test automation!

Run: python 02_variables_datatypes.py
"""

print("=" * 60)
print("📚 Understanding Variables and Data Types")
print("=" * 60)

# ============================================
# DATA TYPE 1: Strings (Text)
# ============================================

print("\n🔤 STRINGS - Text Data")
print("-" * 40)

# Strings can use single or double quotes
url = 'https://www.google.com'
page_title = "Google Search"
username = "test_user_123"

print(f"URL: {url}")
print(f"Title: {page_title}")
print(f"Username: {username}")

# Multi-line strings
test_description = """
This is a comprehensive test for
the login functionality. It verifies
that users can log in successfully.
"""
print(f"Test Description: {test_description}")

# String operations
password = "SecurePass123"
print(f"\nPassword length: {len(password)} characters")
print(f"Contains numbers: {'123' in password}")
print(f"First 6 chars: {password[:6]}")
print(f"Last 3 chars: {password[-3:]}")

# ============================================
# DATA TYPE 2: Integers (Whole Numbers)
# ============================================

print("\n🔢 INTEGERS - Whole Numbers")
print("-" * 40)

total_test_cases = 100
executed_tests = 85
remaining_tests = total_test_cases - executed_tests
test_cycles = 5

print(f"Total test cases: {total_test_cases}")
print(f"Executed: {executed_tests}")
print(f"Remaining: {remaining_tests}")
print(f"Test cycles: {test_cycles}")

# Integer operations
average_tests_per_cycle = total_test_cases // test_cycles
print(f"Average tests per cycle: {average_tests_per_cycle}")

# ============================================
# DATA TYPE 3: Floats (Decimal Numbers)
# ============================================

print("\n💯 FLOATS - Decimal Numbers")
print("-" * 40)

response_time = 2.35  # seconds
pass_percentage = 87.5
cpu_usage = 45.678

print(f"Response time: {response_time} seconds")
print(f"Pass percentage: {pass_percentage}%")
print(f"CPU usage: {cpu_usage}%")

# Formatting floats
print(f"CPU (rounded to 2 decimals): {cpu_usage:.2f}%")

# ============================================
# DATA TYPE 4: Booleans (True/False)
# ============================================

print("\n✅ BOOLEANS - True or False")
print("-" * 40)

# Booleans represent yes/no, on/off, true/false
is_test_passed = True
is_bug_found = False
is_enabled = True
has_permission = True

print(f"Test passed: {is_test_passed}")
print(f"Bug found: {is_bug_found}")
print(f"Feature enabled: {is_enabled}")
print(f"Has permission: {has_permission}")

# Boolean operations
can_execute_test = is_enabled and has_permission
print(f"Can execute test: {can_execute_test}")

should_investigate = is_bug_found or not is_test_passed
print(f"Should investigate: {should_investigate}")

# ============================================
# DATA TYPE 5: Lists (Ordered Collections)
# ============================================

print("\n📋 LISTS - Collections of Items")
print("-" * 40)

# Lists can hold multiple items
test_statuses = ["Pass", "Fail", "Pass", "Skip", "Pass"]
response_times = [1.2, 2.5, 1.8, 3.1, 2.0]

print(f"Test results: {test_statuses}")
print(f"Number of tests: {len(test_statuses)}")
print(f"First result: {test_statuses[0]}")
print(f"Last result: {test_statuses[-1]}")

# List operations
browsers = ["Chrome", "Firefox", "Edge"]
print(f"\nSupported browsers: {browsers}")

browsers.append("Safari")  # Add item
print(f"After adding Safari: {browsers}")

browsers.remove("Edge")  # Remove item
print(f"After removing Edge: {browsers}")

# ============================================
# DATA TYPE 6: Dictionaries (Key-Value Pairs)
# ============================================

print("\n📖 DICTIONARIES - Key-Value Storage")
print("-" * 40)

# Dictionaries store data as key-value pairs
# Perfect for test data!
test_user = {
    "username": "qa_engineer",
    "password": "Test@1234",
    "email": "qa@example.com",
    "role": "tester",
    "active": True
}

print(f"User data: {test_user}")
print(f"Username: {test_user['username']}")
print(f"Email: {test_user['email']}")
print(f"Is active: {test_user['active']}")

# Test results dictionary
test_results = {
    "total": 100,
    "passed": 87,
    "failed": 10,
    "skipped": 3
}

print(f"\nTest Summary:")
for key, value in test_results.items():
    print(f"  {key.title()}: {value}")

# ============================================
# DATA TYPE 7: None (No Value)
# ============================================

print("\n❓ NONE - Represents No Value")
print("-" * 40)

# None represents absence of value
error_message = None
bug_id = None

print(f"Error message: {error_message}")
print(f"Bug ID: {bug_id}")

if error_message is None:
    print("No errors found!")

# ============================================
# TYPE CHECKING AND CONVERSION
# ============================================

print("\n🔍 Checking and Converting Types")
print("-" * 40)

# Check types
num = 42
text = "100"
decimal = 3.14

print(f"Type of {num}: {type(num)}")
print(f"Type of '{text}': {type(text)}")
print(f"Type of {decimal}: {type(decimal)}")

# Type conversion
text_number = "250"
real_number = int(text_number)
print(f"\nConverted '{text_number}' to integer: {real_number}")
print(f"Now we can do math: {real_number + 50}")

number_to_text = str(500)
print(f"Converted 500 to string: '{number_to_text}'")

# ============================================
# PRACTICAL EXAMPLE: Test Report
# ============================================

print("\n" + "=" * 60)
print("🎯 PRACTICAL EXAMPLE: Automated Test Report")
print("=" * 60)

# Test data
project_name = "E-commerce Website"
test_suite = "Checkout Flow"
total_tests = 45
passed = 40
failed = 3
skipped = 2
execution_time = 125.5  # seconds

# Calculations
pass_rate = (passed / total_tests) * 100
fail_rate = (failed / total_tests) * 100
avg_time_per_test = execution_time / total_tests

# Report generation
print(f"\n📊 TEST EXECUTION REPORT")
print(f"{'=' * 60}")
print(f"Project: {project_name}")
print(f"Suite: {test_suite}")
print(f"\n📈 Results:")
print(f"  Total Tests: {total_tests}")
print(f"  ✅ Passed: {passed} ({pass_rate:.1f}%)")
print(f"  ❌ Failed: {failed} ({fail_rate:.1f}%)")
print(f"  ⏭️  Skipped: {skipped}")
print(f"\n⏱️  Performance:")
print(f"  Total Time: {execution_time} seconds")
print(f"  Avg Time/Test: {avg_time_per_test:.2f} seconds")

# Status determination
if pass_rate >= 95:
    status = "✅ EXCELLENT"
    recommendation = "Deploy to production"
elif pass_rate >= 85:
    status = "⚠️  GOOD"
    recommendation = "Review failed tests, then deploy"
elif pass_rate >= 70:
    status = "⚠️  FAIR"
    recommendation = "Fix critical issues before deploy"
else:
    status = "❌ POOR"
    recommendation = "DO NOT DEPLOY - Major issues found"

print(f"\n🎯 Overall Status: {status}")
print(f"📋 Recommendation: {recommendation}")

# ============================================
# COMPLETION
# ============================================

print("\n" + "=" * 60)
print("🎉 Excellent Work! You now understand data types!")
print("=" * 60)

print("\n📝 What you learned:")
print("✅ Strings (text)")
print("✅ Integers (whole numbers)")
print("✅ Floats (decimals)")
print("✅ Booleans (True/False)")
print("✅ Lists (collections)")
print("✅ Dictionaries (key-value pairs)")
print("✅ None (no value)")
print("✅ Type conversion")

print("\n🎯 CHALLENGE:")
print("1. Create a dictionary for a different test user")
print("2. Make a list of at least 5 test case names")
print("3. Calculate pass rate for: 75 passed out of 80 total")
print("4. Create variables for browser name, version, and compatible (boolean)")
print("5. Print a formatted report with all this data")

print("\n➡️  Next: Run 03_control_flow.py")
