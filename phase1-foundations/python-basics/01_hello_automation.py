"""
🎉 Welcome to Your First Python Script!

This script introduces you to Python basics.
Run it and see what happens!

How to run:
    python 01_hello_automation.py
"""

# ============================================
# PART 1: Your First Python Code
# ============================================

print("=" * 10)
print("🚀 Hello, Automation Engineer!")
print("=" * 10)

# The print() function displays text on the screen
# Try changing the text above and run the script again!

# ============================================
# PART 2: Comments
# ============================================

# This is a single-line comment
# Comments are notes for humans, Python ignores them
# Use comments to explain your code

"""
This is a multi-line comment.
You can write multiple lines here.
Great for longer explanations!
"""

# ============================================
# PART 3: Basic Math Operations
# ============================================

print("\n📊 Python Can Do Math:")
print("2 + 2 =", 2 + 2)
print("10 - 3 =", 10 - 3)
print("5 * 4 =", 1342323125124 * 2342435323)
print("15 / 3 =", 15 / 3)
print("10 // 3 =", 10 // 3, "(floor division)")
print("10 % 3 =", 10 % 3, "(remainder/modulo)")
print("2 ** 3 =", 2 ** 3, "(2 to the power of 3)")

# ============================================
# PART 4: Variables - Storage Containers
# ============================================

print("\n📦 Variables - Storing Information:")

# A variable is like a labeled box that stores data
my_name = "Future QA Engineer"
my_age = 25
is_learning_automation = True

print(f"Name: {my_name}")
print(f"Age: {my_age}")
print(f"Learning Automation: {is_learning_automation}")

# Variables can change!
my_age = my_age + 1
print(f"Age after birthday: {my_age}")

# ============================================
# PART 5: Basic Input/Output
# ============================================

print("\n💬 Let's Interact:")

# Get user input (try uncommenting the lines below)
# user_name = input("What's your name? ")
# print(f"Nice to meet you, {user_name}!")

# For now, let's simulate it
user_name = "Adrian"  # Change this to your name!
print(f"Nice to meet you, {user_name}!")

# ============================================
# PART 6: String Operations
# ============================================

print("\n✏️ Playing with Text (Strings):")

greeting = "Hello"
subject = "Selenium"

# Combining strings (concatenation)
message = greeting + ", " + subject + "!"
print(message)

# String formatting (f-strings) - Modern and clean!
message2 = f"{greeting}, {subject}!"
print(message2)

# String methods
text = "automation testing"
print(f"Uppercase: {text.upper()}")
print(f"Capitalized: {text.title()}")
print(f"Length: {len(text)} characters")

# ============================================
# PART 7: Multiple Variables
# ============================================

print("\n🎯 Working with Multiple Variables:")

# You can assign multiple variables at once
x, y, z = 10, 20, 30
print(f"x = {x}, y = {y}, z = {z}")

# Swapping values
a = 100
b = 200
print(f"Before swap: a = {a}, b = {b}")

a, b = b, a  # Python magic!
print(f"After swap: a = {a}, b = {b}")

# ============================================
# PART 8: Your First Mini Program
# ============================================

print("\n🎮 Mini Program: Test Result Calculator")

test_cases_written = 50
test_cases_passed = 45
test_cases_failed = test_cases_written - test_cases_passed
pass_rate = (test_cases_passed / test_cases_written) * 100

print(f"Total Tests: {test_cases_written}")
print(f"Passed: {test_cases_passed}")
print(f"Failed: {test_cases_failed}")
print(f"Pass Rate: {pass_rate}%")

if pass_rate >= 90:
    print("✅ Excellent! Release is ready!")
elif pass_rate >= 70:
    print("⚠️ Good, but needs improvement.")
else:
    print("❌ Critical issues! Do not release!")

# ============================================
# CONGRATULATIONS!
# ============================================

print("\n" + "=" * 50)
print("🎉 CONGRATULATIONS! You completed your first Python script!")
print("=" * 50)

print("\n📝 What you learned:")
print("✅ How to print output")
print("✅ How to write comments")
print("✅ Basic math operations")
print("✅ Variables and data types")
print("✅ String operations")
print("✅ Simple calculations")

print("\n🎯 CHALLENGE TIME!")
print("Try these modifications:")
print("1. Change your name variable to your actual name")
print("2. Create variables for your favorite number and color")
print("3. Print them in a creative way")
print("4. Calculate your age in days (age * 365)")
print("5. Create a message about your automation journey")

print("\n➡️  Next: Run 02_variables_datatypes.py")
