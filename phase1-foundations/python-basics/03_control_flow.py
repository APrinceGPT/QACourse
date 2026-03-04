"""
🔀 Control Flow - Making Decisions and Loops

Learn how to make your code make decisions and repeat actions.
Essential for test automation logic!

Run: python 03_control_flow.py
"""

print("=" * 60)
print("🔀 Control Flow: Decisions and Loops")
print("=" * 60)

# ============================================
# IF STATEMENTS - Making Decisions
# ============================================

print("\n🤔 IF STATEMENTS - Decision Making")
print("-" * 40)

# Basic if statement
test_result = "Pass"

if test_result == "Pass":
    print("✅ Test passed! Good job!")

# If-else statement
bug_severity = "Critical"

if bug_severity == "Critical":
    print("🚨 Critical bug! Stop deployment!")
else:
    print("✅ No critical bugs, continue deployment")

# If-elif-else statement
response_time = 1.8  # seconds

print(f"\n⏱️  Response Time: {response_time}s")

if response_time < 1.0:
    print("⚡ Excellent performance!")
elif response_time < 2.0:
    print("✅ Good performance")
elif response_time < 3.0:
    print("⚠️  Acceptable performance")
else:
    print("❌ Poor performance!")

# ============================================
# COMPARISON OPERATORS
# ============================================

print("\n⚖️  COMPARISON OPERATORS")
print("-" * 40)

passed_tests = 85
total_tests = 100

print(f"Passed: {passed_tests}, Total: {total_tests}")
print(f"Equal (==): {passed_tests == total_tests}")
print(f"Not equal (!=): {passed_tests != total_tests}")
print(f"Greater than (>): {passed_tests > 80}")
print(f"Less than (<): {passed_tests < 90}")
print(f"Greater or equal (>=): {passed_tests >= 85}")
print(f"Less or equal (<=): {passed_tests <= 85}")

# ============================================
# LOGICAL OPERATORS
# ============================================

print("\n🔗 LOGICAL OPERATORS (and, or, not)")
print("-" * 40)

# AND operator - all conditions must be True
browser = "Chrome"
browser_version = 120
is_supported = browser == "Chrome" and browser_version >= 100

print(f"Browser: {browser}, Version: {browser_version}")
print(f"Is supported: {is_supported}")

# OR operator - at least one condition must be True
environment = "staging"
is_test_env = environment == "staging" or environment == "dev"
print(f"Is test environment: {is_test_env}")

# NOT operator - reverses the boolean value
is_production = False
can_run_destructive_tests = not is_production
print(f"Can run destructive tests: {can_run_destructive_tests}")

# Complex conditions
test_passed = True
execution_time = 2.5
no_errors = True

is_test_successful = test_passed and execution_time < 3.0 and no_errors
print(f"Is test successful: {is_test_successful}")

# ============================================
# FOR LOOPS - Repeating Actions
# ============================================

print("\n🔁 FOR LOOPS - Iterating Over Items")
print("-" * 40)

# Loop through a list
browsers = ["Chrome", "Firefox", "Edge", "Safari"]

print("Testing on browsers:")
for browser in browsers:
    print(f"  🌐 Running tests on {browser}")

# Loop with index
test_cases = ["Login Test", "Checkout Test", "Search Test"]

print("\nTest execution:")
for index, test_case in enumerate(test_cases, start=1):
    print(f"  {index}. Executing {test_case}...")

# Loop through a range
print("\nRunning 5 test iterations:")
for i in range(1, 6):
    print(f"  Iteration {i} completed ✅")

# Loop through dictionary
test_results = {
    "Login": "Pass",
    "Checkout": "Pass",
    "Search": "Fail",
    "Profile": "Pass"
}

print("\nTest Results Summary:")
for test_name, result in test_results.items():
    if result == "Pass":
        print(f"  ✅ {test_name}: {result}")
    else:
        print(f"  ❌ {test_name}: {result}")

# ============================================
# WHILE LOOPS - Repeat Until Condition is False
# ============================================

print("\n🔄 WHILE LOOPS - Repeat Until Condition Changes")
print("-" * 40)

# Basic while loop
retry_count = 0
max_retries = 3

print("Attempting to connect to server...")
while retry_count < max_retries:
    retry_count += 1
    print(f"  Attempt {retry_count}...")
    
    # Simulating connection success on 3rd attempt
    if retry_count == 3:
        print("  ✅ Connected successfully!")
        break
else:
    print("  ❌ Failed after all retries")

# While loop with dynamic condition
tests_remaining = 5

print("\nExecuting tests:")
while tests_remaining > 0:
    print(f"  Tests remaining: {tests_remaining}")
    tests_remaining -= 1
print("  All tests completed! 🎉")

# ============================================
# BREAK and CONTINUE
# ============================================

print("\n⏭️  BREAK and CONTINUE")
print("-" * 40)

# BREAK - Exit loop immediately
print("Finding first failed test:")
test_statuses = ["Pass", "Pass", "Fail", "Pass", "Pass"]

for index, status in enumerate(test_statuses, start=1):
    print(f"  Test {index}: {status}")
    if status == "Fail":
        print("  ⚠️  First failure found! Stopping...")
        break

# CONTINUE - Skip to next iteration
print("\nProcessing only failed tests:")
all_results = ["Pass", "Fail", "Pass", "Fail", "Skip"]

for index, result in enumerate(all_results, start=1):
    if result != "Fail":
        continue  # Skip non-failed tests
    print(f"  🔍 Investigating Test {index} (Failed)")

# ============================================
# NESTED LOOPS
# ============================================

print("\n🔢 NESTED LOOPS - Loops Within Loops")
print("-" * 40)

browsers = ["Chrome", "Firefox"]
test_cases = ["Login", "Checkout"]

print("Cross-browser testing:")
for browser in browsers:
    for test_case in test_cases:
        print(f"  Running '{test_case}' on {browser}")

# ============================================
# LIST COMPREHENSIONS - Compact Loops
# ============================================

print("\n✨ LIST COMPREHENSIONS - Elegant Loops")
print("-" * 40)

# Traditional way
response_times = [1.2, 2.5, 1.8, 3.1, 2.0]
slow_responses = []

for time in response_times:
    if time > 2.0:
        slow_responses.append(time)

print(f"Slow responses (traditional): {slow_responses}")

# List comprehension way (same result, one line!)
slow_responses_v2 = [time for time in response_times if time > 2.0]
print(f"Slow responses (comprehension): {slow_responses_v2}")

# Another example
test_ids = [1, 2, 3, 4, 5]
test_names = [f"Test_Case_{id}" for id in test_ids]
print(f"Generated test names: {test_names}")

# ============================================
# PRACTICAL EXAMPLE: Test Validator
# ============================================

print("\n" + "=" * 60)
print("🎯 PRACTICAL EXAMPLE: Automated Test Validator")
print("=" * 60)

# Test execution data
test_suite = [
    {"name": "Login Test", "status": "Pass", "time": 1.5},
    {"name": "Registration Test", "status": "Pass", "time": 2.8},
    {"name": "Checkout Test", "status": "Fail", "time": 3.2},
    {"name": "Search Test", "status": "Pass", "time": 1.1},
    {"name": "Profile Test", "status": "Skip", "time": 0.0},
    {"name": "Payment Test", "status": "Fail", "time": 2.5},
]

print(f"\n📊 Analyzing {len(test_suite)} test cases...")

# Initialize counters
passed = 0
failed = 0
skipped = 0
total_time = 0
slow_tests = []
failed_tests = []

# Process each test
for test in test_suite:
    name = test["name"]
    status = test["status"]
    time = test["time"]
    
    # Count statuses
    if status == "Pass":
        passed += 1
        status_icon = "✅"
    elif status == "Fail":
        failed += 1
        failed_tests.append(name)
        status_icon = "❌"
    else:
        skipped += 1
        status_icon = "⏭️ "
    
    # Track slow tests
    if time > 2.5:
        slow_tests.append(name)
    
    # Add to total time
    total_time += time
    
    # Print test result
    print(f"{status_icon} {name}: {status} ({time}s)")

# Calculate statistics
total = len(test_suite)
pass_rate = (passed / total) * 100 if total > 0 else 0
avg_time = total_time / total if total > 0 else 0

# Generate report
print(f"\n{'=' * 60}")
print(f"📈 SUMMARY REPORT")
print(f"{'=' * 60}")
print(f"Total Tests: {total}")
print(f"✅ Passed: {passed} ({pass_rate:.1f}%)")
print(f"❌ Failed: {failed}")
print(f"⏭️  Skipped: {skipped}")
print(f"⏱️  Total Time: {total_time:.2f}s")
print(f"⏱️  Avg Time: {avg_time:.2f}s per test")

# Report issues
if failed_tests:
    print(f"\n⚠️  FAILED TESTS:")
    for test in failed_tests:
        print(f"  - {test}")

if slow_tests:
    print(f"\n🐌 SLOW TESTS (>2.5s):")
    for test in slow_tests:
        print(f"  - {test}")

# Overall verdict
print(f"\n{'=' * 60}")
if pass_rate >= 90 and not failed_tests:
    print("✅ BUILD STATUS: PASSED")
    print("🚀 Ready for deployment!")
elif pass_rate >= 70:
    print("⚠️  BUILD STATUS: UNSTABLE")
    print("🔧 Fix failed tests before deployment")
else:
    print("❌ BUILD STATUS: FAILED")
    print("🛑 Critical issues - DO NOT DEPLOY")

# ============================================
# COMPLETION
# ============================================

print("\n" + "=" * 60)
print("🎉 Fantastic! You mastered control flow!")
print("=" * 60)

print("\n📝 What you learned:")
print("✅ If/elif/else statements")
print("✅ Comparison operators (==, !=, >, <, >=, <=)")
print("✅ Logical operators (and, or, not)")
print("✅ For loops")
print("✅ While loops")
print("✅ Break and continue")
print("✅ List comprehensions")

print("\n🎯 CHALLENGE:")
print("1. Create a list of 10 test execution times")
print("2. Use a loop to find the slowest and fastest times")
print("3. Count how many tests took more than 2 seconds")
print("4. Use if/else to categorize each time as fast/medium/slow")
print("5. Calculate average execution time")

print("\n➡️  Next: Run 04_functions.py")
