# 🛠️ Complete Setup Guide - Get Ready to Automate!

This guide will get your machine ready for QA automation in about 30 minutes. Follow each step carefully!

---

## ✅ Step 1: Install Python (5 minutes)

### Download & Install Python 3.11+

1. Go to [python.org/downloads](https://www.python.org/downloads/)
2. Download **Python 3.11** or later for Windows
3. **IMPORTANT:** Check "Add Python to PATH" during installation
4. Click "Install Now"

### Verify Installation

Open PowerShell (or your terminal) and run:
```powershell
python --version
```

You should see: `Python 3.11.x` or higher

---

## ✅ Step 2: Install VS Code (5 minutes)

### Download Visual Studio Code

1. Go to [code.visualstudio.com](https://code.visualstudio.com/)
2. Download and install for Windows
3. Launch VS Code

### Install Essential Extensions

In VS Code, press `Ctrl+Shift+X` and install:
- **Python** (by Microsoft)
- **Robot Framework Language Server** (by Robocorp)
- **GitLens** (optional but recommended)

---

## ✅ Step 3: Install Web Browsers & Drivers (5 minutes)

### Install Chrome (if not already installed)
- Download from [google.com/chrome](https://www.google.com/chrome/)

### Install Firefox (optional for cross-browser testing)
- Download from [mozilla.org/firefox](https://www.mozilla.org/firefox/)

**Note:** We'll use WebDriver Manager to automatically handle driver downloads - no manual driver setup needed!

---

## ✅ Step 4: Set Up Python Virtual Environment (5 minutes)

### Create Your Project Virtual Environment

Open PowerShell and navigate to your project folder:
```powershell
cd "c:\Users\adria\Desktop\AI Project\Upskilling"
```

Create a virtual environment:
```powershell
python -m venv venv
```

Activate it:
```powershell
.\venv\Scripts\Activate
```

You should see `(venv)` at the start of your command line.

**Important:** Always activate your virtual environment before working!

---

## ✅ Step 5: Install Required Python Packages (5 minutes)

With your virtual environment activated, install all required packages:

```powershell
pip install --upgrade pip
pip install selenium
pip install webdriver-manager
pip install robotframework
pip install robotframework-seleniumlibrary
pip install pytest
pip install pytest-html
pip install allure-pytest
pip install requests
pip install pandas
pip install openpyxl
```

### Verify Installation

```powershell
pip list
```

You should see all packages listed.

---

## ✅ Step 6: Install Git (5 minutes)

### Download & Install Git

1. Go to [git-scm.com/downloads](https://git-scm.com/downloads)
2. Download for Windows
3. Install with default settings

### Configure Git

```powershell
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

### Verify
```powershell
git --version
```

---

## ✅ Step 7: Jenkins Setup (Will do in Week 7)

We'll set up Jenkins when we reach Phase 4. For now, just note:
- Jenkins requires Java JDK 11 or later
- We'll install it together with step-by-step instructions

---

## ✅ Step 8: Test Your Setup (5 minutes)

Let's run a quick test to make sure everything works!

### Create a Test File

In VS Code, create a file: `test_setup.py` with this content:

```python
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
```

### Run the Test

```powershell
python test_setup.py
```

**Expected Result:** Chrome browser should open, navigate to Google, and close automatically.

If you see "✅ Test completed!" - **CONGRATULATIONS!** Your setup is complete! 🎉

---

## 🐛 Troubleshooting Common Issues

### Issue: "python is not recognized"
**Fix:** Python not in PATH. Reinstall Python and check "Add Python to PATH"

### Issue: "pip is not recognized"
**Fix:** Run: `python -m pip install --upgrade pip`

### Issue: "Cannot activate virtual environment"
**Fix:** Run PowerShell as Administrator and execute:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Issue: Chrome driver not found
**Fix:** Already handled by webdriver-manager! If issues persist:
```powershell
pip install --upgrade webdriver-manager
```

### Issue: Import errors
**Fix:** Make sure virtual environment is activated (you should see `(venv)`)

### Issue: Browser doesn't open
**Fix:** 
1. Check if Chrome is installed
2. Update Chrome to latest version
3. Try: `pip install --upgrade selenium`

---

## 📋 Quick Reference Commands

### Activate Virtual Environment
```powershell
cd "c:\Users\adria\Desktop\AI Project\Upskilling"
.\venv\Scripts\Activate
```

### Deactivate Virtual Environment
```powershell
deactivate
```

### Install a Package
```powershell
pip install package-name
```

### Update a Package
```powershell
pip install --upgrade package-name
```

### List Installed Packages
```powershell
pip list
```

### Run a Python Script
```powershell
python script_name.py
```

### Run Robot Framework Tests
```powershell
robot test_file.robot
```

### Run Pytest Tests
```powershell
pytest test_file.py -v
```

---

## ✅ Setup Checklist

Mark these off as you complete them:

- [ ] Python 3.11+ installed and in PATH
- [ ] VS Code installed with Python extension
- [ ] Chrome browser installed
- [ ] Virtual environment created and activated
- [ ] All Python packages installed
- [ ] Git installed and configured
- [ ] Test script runs successfully
- [ ] Browser opens and closes automatically

---

## 🎯 Next Steps

Once your setup is complete:

1. ✅ Keep your PowerShell open with venv activated
2. ✅ Navigate to `phase1-foundations/python-basics/`
3. ✅ Open `01_hello_automation.py`
4. ✅ Start your learning journey!

---

## 💡 Pro Tips

1. **Always activate venv** before working
2. **Keep Chrome updated** to avoid driver issues
3. **Use VS Code terminal** - press `` Ctrl+` `` to open
4. **Save work frequently** with Git commits
5. **Take breaks** - automation is marathon, not sprint

---

**Setup Complete? Let's Start Coding! 🚀**

Go back to [README.md](README.md) and begin Phase 1!
