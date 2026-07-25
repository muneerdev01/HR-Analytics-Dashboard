# 🔧 Installation & Verification Guide

## System Requirements

### Minimum Requirements
- Python 3.8+
- 2GB RAM
- 500MB disk space
- Modern web browser

### Recommended
- Python 3.10+
- 4GB RAM
- 1GB disk space
- Chrome/Firefox/Safari

---

## Step 1: Install Python

### Windows
1. Download Python from https://www.python.org/downloads/
2. Run installer
3. **Important**: Check "Add Python to PATH"
4. Click "Install Now"

Verify:
```bash
python --version  # Should show Python 3.8+
pip --version
```

### macOS
```bash
# Using Homebrew (recommended)
brew install python3

# Or download from https://www.python.org/downloads/

# Verify
python3 --version
```

### Linux (Ubuntu/Debian)
```bash
sudo apt-get update
sudo apt-get install python3 python3-pip python3-venv

# Verify
python3 --version
```

---

## Step 2: Clone/Download Project

### Option A: Download as ZIP
1. Go to repository
2. Click "Code" → "Download ZIP"
3. Extract to desired location
4. Navigate to folder

### Option B: Use Git
```bash
git clone https://github.com/YOUR-USERNAME/hr-analytics-dashboard.git
cd hr-analytics-dashboard
```

---

## Step 3: Create Virtual Environment

### Windows
```bash
# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate

# You should see (venv) in command line
```

### macOS/Linux
```bash
# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate

# You should see (venv) in command line
```

---

## Step 4: Install Dependencies

```bash
# Ensure you're in virtual environment (see (venv) prefix)

# Upgrade pip (recommended)
pip install --upgrade pip

# Install requirements
pip install -r requirements.txt

# Verify installation
pip list
```

Expected packages:
- streamlit (1.28.1)
- pandas (2.1.3)
- plotly (5.18.0)
- numpy (1.26.2)
- scipy (1.11.4)
- scikit-learn (1.3.2)
- streamlit-option-menu (0.3.2)
- python-dotenv (1.0.0)

---

## Step 5: Prepare Data File

### Verify Data File
```bash
# Check if CSV file exists in root directory
ls WA_Fn-UseC_-HR-Employee-Attrition.csv  # macOS/Linux
dir WA_Fn-UseC_-HR-Employee-Attrition.csv  # Windows
```

### File Requirements
- Filename: `WA_Fn-UseC_-HR-Employee-Attrition.csv`
- Location: Root directory (same as app.py)
- Format: CSV
- Encoding: UTF-8
- Size: ~230 KB

If file doesn't exist:
1. Extract from `archive (2).zip` if available
2. Place in root directory
3. Verify filename matches exactly

---

## Step 6: Run Dashboard

### First Time
```bash
# Make sure virtual environment is activated (see (venv) prefix)

# Run the dashboard
streamlit run app.py
```

### Expected Output
```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501

  For better performance, install watchdog with: pip install watchdog
```

### Auto-Opens Browser
- App automatically opens at `http://localhost:8501`
- If not, manually open browser to that address

### Running Again
```bash
# Activate virtual environment first
source venv/bin/activate  # or: venv\Scripts\activate on Windows

# Run dashboard
streamlit run app.py
```

---

## Step 7: Verify Installation

### Check Dashboard Loads
1. Open browser to `http://localhost:8501`
2. Should see "HR Analytics Dashboard" title
3. 8 KPI cards visible at top
4. Sidebar with filters on left
5. Charts loading

### Check Features
- [ ] KPI cards display numbers
- [ ] Filters work (select different values)
- [ ] Charts render (no errors)
- [ ] Navigation menu works
- [ ] Pages load quickly
- [ ] No console errors

### Debug Common Issues

**Issue: Module not found**
```bash
# Reinstall dependencies
pip install --upgrade -r requirements.txt
```

**Issue: Data file not found**
```bash
# Check file exists
ls WA_Fn-UseC_-HR-Employee-Attrition.csv

# Check working directory
pwd  # or: cd to correct folder
```

**Issue: Port already in use**
```bash
# Use different port
streamlit run app.py --server.port=8502
```

**Issue: Slow performance**
```bash
# Clear Streamlit cache
rm -rf ~/.streamlit/cache*
# Then restart: streamlit run app.py
```

---

## Troubleshooting Checklist

### Before Running
- [ ] Python 3.8+ installed
- [ ] Virtual environment created
- [ ] Virtual environment activated
- [ ] Dependencies installed (`pip list` shows all packages)
- [ ] CSV file in root directory
- [ ] No previous streamlit running on port 8501

### After Running
- [ ] Browser opens to http://localhost:8501
- [ ] Dashboard title visible
- [ ] KPI values shown
- [ ] No error messages in terminal

### If Issues Persist

**Check Python Installation**
```bash
python --version
python -m pip --version
```

**Check Virtual Environment**
```bash
# Linux/Mac
which python  # Should show path in venv

# Windows
where python  # Should show path in venv
```

**Check Dependencies**
```bash
pip list
pip check  # Shows dependency issues
```

**Check File Path**
```bash
pwd           # Shows current directory
ls -la        # Shows all files
```

---

## Advanced Setup

### Custom Python Interpreter

If you have multiple Python versions:

```bash
# Use specific Python version
python3.11 -m venv venv

# Or point to specific interpreter
/usr/bin/python3.11 -m venv venv
```

### Install in User Location

Instead of global site-packages:

```bash
pip install --user -r requirements.txt
```

### Development Mode

For contributing or extending:

```bash
# Install with development dependencies
pip install -r requirements.txt
pip install black flake8 pytest

# Format code
black *.py

# Check code quality
flake8 *.py

# Run tests (when available)
pytest
```

---

## Performance Tuning

### For Large Datasets

```python
# In app.py, add:
@st.cache_resource
def load_data():
    return HRDataProcessor('data.csv')

@st.cache_data(ttl=3600)  # Cache for 1 hour
def get_analysis(filters):
    return processor.get_filtered_data(filters)
```

### Reduce Memory Usage

```bash
# Run with smaller cache
streamlit run app.py --client.maxUploadSize=100
```

### Faster Rendering

```bash
# Disable unnecessary features
streamlit run app.py --logger.level=warning
```

---

## Installation Verification Script

Save as `verify_install.py`:

```python
#!/usr/bin/env python3

import sys
import importlib

def check_python():
    """Check Python version"""
    version = sys.version_info
    if version.major == 3 and version.minor >= 8:
        print(f"✅ Python {version.major}.{version.minor} OK")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor} (Need 3.8+)")
        return False

def check_packages():
    """Check required packages"""
    packages = {
        'streamlit': '1.28.1',
        'pandas': '2.1.3',
        'plotly': '5.18.0',
        'numpy': '1.26.2',
        'scipy': '1.11.4',
        'sklearn': '1.3.2',
    }
    
    all_ok = True
    for package, version in packages.items():
        try:
            mod = importlib.import_module(package)
            print(f"✅ {package} installed")
        except ImportError:
            print(f"❌ {package} NOT installed")
            all_ok = False
    
    return all_ok

def check_data_file():
    """Check data file exists"""
    import os
    
    filename = 'WA_Fn-UseC_-HR-Employee-Attrition.csv'
    if os.path.exists(filename):
        size = os.path.getsize(filename)
        print(f"✅ Data file found ({size:,} bytes)")
        return True
    else:
        print(f"❌ Data file NOT found")
        return False

def main():
    print("=== Installation Verification ===\n")
    
    results = {
        'Python': check_python(),
        'Packages': check_packages(),
        'Data File': check_data_file(),
    }
    
    print("\n=== Summary ===")
    all_ok = all(results.values())
    
    for check, result in results.items():
        status = "✅" if result else "❌"
        print(f"{status} {check}")
    
    if all_ok:
        print("\n🎉 All checks passed! Run: streamlit run app.py")
        return 0
    else:
        print("\n⚠️  Some checks failed. See above for details.")
        return 1

if __name__ == '__main__':
    sys.exit(main())
```

Run verification:
```bash
python verify_install.py
```

---

## Docker Installation (Alternative)

### If Docker is Installed

```bash
# Build image
docker build -t hr-analytics .

# Run container
docker run -p 8501:8501 hr-analytics

# Access at http://localhost:8501
```

---

## Uninstallation

### Clean Removal

```bash
# Deactivate virtual environment
deactivate

# Remove virtual environment
rm -rf venv  # or: rmdir /s venv on Windows

# Remove cache
rm -rf .streamlit
rm -rf ~/.streamlit
```

---

## Getting Help

### Common Resources
1. **Python Issues**: https://www.python.org/faq/
2. **Streamlit Issues**: https://discuss.streamlit.io
3. **Project Issues**: See README.md or GETTING_STARTED.md

### Diagnostic Information to Provide

When seeking help, provide:
```bash
python --version
pip --version
pip list
streamlit --version
uname -a  # System info (Linux/Mac)
```

---

## Next Steps

Once installed successfully:

1. **Explore the dashboard** - Open http://localhost:8501
2. **Read documentation** - Start with GETTING_STARTED.md
3. **Try filters** - Use sidebar to filter data
4. **Review charts** - Explore all visualizations
5. **Customize** - See CONFIG.md for customization

---

## Quick Reference

### Most Common Commands

```bash
# Activate environment
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate      # Windows

# Deactivate environment
deactivate

# Install packages
pip install -r requirements.txt

# Run dashboard
streamlit run app.py

# Run on different port
streamlit run app.py --server.port=8502

# Clear cache and run
rm -rf ~/.streamlit && streamlit run app.py
```

---

**Installation Complete!** 🚀

Proceed to GETTING_STARTED.md for next steps.

