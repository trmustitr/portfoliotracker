"""
test_installation.py - Verify that all dependencies are installed correctly
"""

import sys

def test_imports():
    """Test if all required libraries can be imported."""
    print("🔍 Checking Python dependencies...\n")
    
    dependencies = {
        'pandas': 'Data manipulation',
        'numpy': 'Numerical computations',
        'yfinance': 'Yahoo Finance data',
        'matplotlib': 'Plotting & visualization',
        'requests': 'HTTP requests'
    }
    
    all_good = True
    
    for package, description in dependencies.items():
        try:
            __import__(package)
            print(f"✓ {package:<15} - {description}")
        except ImportError:
            print(f"✗ {package:<15} - {description} [MISSING]")
            all_good = False
    
    print("\n" + "="*50)
    
    if all_good:
        print("✓ All dependencies installed successfully!")
        print("\nYou can now run:")
        print("  python main.py")
        print("  python main.py --demo")
        print("  python quick_start.py")
    else:
        print("✗ Some dependencies are missing!")
        print("\nRun: pip install -r requirements.txt")
    
    return all_good


def test_internet():
    """Test if internet connection is available."""
    print("\n🌐 Checking internet connection...\n")
    
    try:
        import requests
        response = requests.get('https://query1.finance.yahoo.com/', timeout=5)
        if response.status_code == 404 or response.status_code == 200:  # Yahoo returns 404 for root
            print("✓ Can reach Yahoo Finance API")
            return True
    except:
        print("✗ Cannot reach Yahoo Finance API")
        print("  Check your internet connection")
        return False


def test_python_version():
    """Test Python version."""
    print("\n🐍 Checking Python version...\n")
    
    required_version = (3, 8)
    current_version = sys.version_info[:2]
    
    print(f"Python version: {sys.version.split()[0]}")
    
    if current_version >= required_version:
        print(f"✓ Python {current_version[0]}.{current_version[1]} (Requirement: 3.8+)")
        return True
    else:
        print(f"✗ Python {current_version[0]}.{current_version[1]} (Requirement: 3.8+)")
        return False


def test_yahoo_finance():
    """Test Yahoo Finance connectivity."""
    print("\n📊 Testing Yahoo Finance data retrieval...\n")
    
    try:
        import yfinance as yf
        print("  Fetching Apple (AAPL) data...")
        stock = yf.Ticker("AAPL")
        info = stock.info
        
        price = info.get('regularMarketPrice')
        name = info.get('longName')
        
        if price and name:
            print(f"✓ Successfully retrieved data")
            print(f"  {name}: ${price}")
            return True
        else:
            print("✗ Incomplete data received")
            return False
    except Exception as e:
        print(f"✗ Error: {str(e)}")
        return False


if __name__ == "__main__":
    print("="*50)
    print("📋 INSTALLATION VERIFICATION")
    print("="*50)
    
    tests = [
        ("Python Version", test_python_version),
        ("Dependencies", test_imports),
        ("Internet Connection", test_internet),
        ("Yahoo Finance API", test_yahoo_finance),
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"\n⚠️ Error in {test_name}: {str(e)}")
            results.append((test_name, False))
    
    print("\n" + "="*50)
    print("📊 SUMMARY")
    print("="*50)
    
    for name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status} - {name}")
    
    all_pass = all(r for _, r in results)
    
    print("\n" + "="*50)
    if all_pass:
        print("🎉 All systems ready! Run: python main.py")
    else:
        print("⚠️ Some checks failed. Review above.")
    print("="*50)
    
    sys.exit(0 if all_pass else 1)
