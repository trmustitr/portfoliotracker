# 🚀 GETTING STARTED GUIDE

## Installation (Windows)

### Step 1: Download Python
1. Visit [python.org](https://www.python.org/downloads/)
2. Download Python 3.8 or higher
3. **IMPORTANT**: Check "Add Python to PATH" during installation

### Step 2: Navigate to Project
```bash
cd c:\Users\mustafa\Desktop\asdasd\asd\portfolio_tracker
```

### Step 3: Run Setup (Automatic)
```bash
setup.bat
```

This will:
- Create a virtual environment
- Install all dependencies
- Set up the project automatically

### Step 4: Activate Virtual Environment (Future runs)
```bash
venv\Scripts\activate.bat
```

---

## Installation (macOS/Linux)

### Step 1: Install Python (if needed)
```bash
# macOS (using Homebrew)
brew install python3

# Ubuntu/Debian
sudo apt-get install python3 python3-venv
```

### Step 2: Navigate to Project
```bash
cd portfolio_tracker
```

### Step 3: Run Setup (Automatic)
```bash
bash setup.sh
```

### Step 4: Activate Virtual Environment (Future runs)
```bash
source venv/bin/activate
```

---

## Running the Application

### Option 1: Interactive Mode (Recommended)
```bash
python main.py
```
Menu-driven interface where you can:
- Add/remove stocks
- Create custom portfolios
- Analyze date ranges
- Generate visualizations
- Export reports

### Option 2: Demo Mode (Automatic Example)
```bash
python main.py --demo
```
Automatically creates a sample portfolio and generates visualizations

### Option 3: Quick Start Examples
```bash
python quick_start.py
```
Choose from pre-configured portfolio examples:
- Technology Portfolio
- Dividend Portfolio
- Balanced Portfolio

---

## Step-by-Step Walkthrough

### First Time Usage (Interactive Mode)

**Step 1: Start Application**
```
$ python main.py
```

**Step 2: View Menu**
```
📋 MENU:
  1. View Portfolio
  2. Add Stock
  3. Remove Stock
  4. Visualize Portfolio (Date Range)
  5. Export Report
  6. Exit

Select option (1-6): 
```

**Step 3: Add Stocks**
```
Select option (1-6): 2
Enter stock symbol (e.g., AAPL): AAPL
Enter allocation percentage (0-100): 25
✓ Added AAPL (25%) - Allocation: $2,500,000.00
```

Repeat for more stocks:
```
Select option (1-6): 2
Enter stock symbol (e.g., AAPL): MSFT
Enter allocation percentage (0-100): 20
✓ Added MSFT (20%) - Allocation: $2,000,000.00
```

**Step 4: View Portfolio**
```
Select option (1-6): 1

============================================================
📊 PORTFOLIO: MY_PORTFOLIO
============================================================
  AAPL     |  25.00% | $  2,500,000.00
  MSFT     |  20.00% | $  2,000,000.00
  TOTAL    |  45.00% | $ 10,000,000.00
============================================================
```

**Step 5: Visualize & Analyze**
```
Select option (1-6): 4

Enter date range (format: YYYY-MM-DD)
Start date: 2024-01-01
End date: 2025-02-25

📥 Fetching data from 2024-01-01 to 2025-02-25...
  ✓ AAPL
  ✓ MSFT
✓ Chart saved as: portfolio_analysis_20250225_120345.png
```

**Step 6: Export Report**
```
Select option (1-6): 5

Enter date range for report (format: YYYY-MM-DD)
Start date: 2024-01-01
End date: 2025-02-25

📥 Fetching data from 2024-01-01 to 2025-02-25...
  ✓ AAPL
  ✓ MSFT
✓ Report exported to: portfolio_report_20250225_120345.csv
```

---

## Common Stock Symbols

### Technology
- AAPL, MSFT, GOOGL, AMZN, NVDA, TSLA, META

### Finance
- JPM, BAC, GS, WFC, MS, SCHW, ICE

### Healthcare
- JNJ, UNH, PFE, ABBV, LLY, MRK

### Retail
- WMT, TGT, AMZN, COST, LOW, HD, NKE

### Energy
- XOM, CVX, EOG, MPC

### Consumer
- PG, KO, PEP, MCD, MDLZ

---

## Output Files Explained

### Portfolio Data
```
portfolio_data/
├── my_portfolio.json       # Your portfolio configuration
└── demo_portfolio.json     # Demo portfolio
```

### Generated Reports
```
portfolio_analysis_20250225_120345.png   # Visualizations
portfolio_report_20250225_120345.csv     # Data export
```

### CSV Report Columns
- Date
- Each Stock Name (closing price)
- Total
- Daily Return %
- Cumulative Return %

---

## Chart Elements Explained

The visualization includes 4 charts:

### 1. **Portfolio Total Value** (Top Left)
- Shows total portfolio worth over time
- Shaded area under the line

### 2. **Individual Stock Values** (Top Right)
- Value of each holding separately
- Helps identify which stocks performed best

### 3. **Allocation Pie Chart** (Bottom Left)
- Shows percentage of portfolio in each stock
- Visual representation of diversification

### 4. **Performance Metrics** (Bottom Right)
- **Total Return**: Percentage gain/loss
- **Max Value/Min Value**: Peak and trough
- **Volatility**: Annualized risk measure
- **Sharpe Ratio**: Risk-adjusted return

---

## FAQ & Troubleshooting

### Q: Python command not found
**A:** Make sure Python is in PATH
```bash
# Check Python version
python --version
# or
python3 --version
```

### Q: Stock not found
**A:** Verify the stock symbol:
- Use uppercase: AAPL not aapl
- Check [Yahoo Finance](https://finance.yahoo.com)
- Try major stocks first: AAPL, MSFT, GOOGL

### Q: No data for date range
**A:** Yahoo Finance limits:
- Stock must exist on date (before IPO = no data)
- Try more recent dates
- Format: YYYY-MM-DD

### Q: Chart not displaying
**A:** On servers/SSH:
- Charts are auto-saved to PNG
- Check portfolio_analysis_*.png files

### Q: Virtual environment issues
**A:** Recreate environment:
```bash
# Remove old environment
rmdir /s venv  # Windows
rm -rf venv    # macOS/Linux

# Run setup again
setup.bat      # Windows
bash setup.sh  # macOS/Linux
```

### Q: Dependency conflicts
**A:** Update pip first:
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

---

## Advanced Usage

### Creating Custom Portfolios

Edit code to create multiple portfolios:
```python
tech_tracker = PortfolioTracker("tech_stocks")
dividend_tracker = PortfolioTracker("dividend_stocks")
```

### Analyzing Different Time Periods

```
Date Format: YYYY-MM-DD

Last Week:        2025-02-18 to 2025-02-25
Last Month:       2025-01-25 to 2025-02-25
Last Quarter:     2024-11-25 to 2025-02-25
Last Year:        2024-02-25 to 2025-02-25
```

### Batch Stock Addition

Run demo to load sample portfolio:
```bash
python main.py --demo
```

Then modify menu to add multiple stocks programmatically.

---

## Performance Indicators

| Metric | Good Value | Notes |
|--------|-----------|-------|
| Sharpe Ratio | > 1.0 | Higher is better |
| Volatility | < 20% | Lower is less risky |
| Max Drawdown | > -50% | Larger drops are worse |
| Total Return | > 10% | Annual benchmark |

---

## Tips for Success

1. **Start Small**: Add 3-5 stocks first
2. **Use Real Scenarios**: Replicate allocations you're studying
3. **Track Long Periods**: At least 1 year for meaningful analysis
4. **Compare Allocations**: See how different weights affect results
5. **Export Data**: Use CSV for further analysis in Excel

---

## Next Steps

- ✅ Run demo: `python main.py --demo`
- ✅ Create your first portfolio
- ✅ Try different allocations
- ✅ Export reports for analysis
- ✅ Modify code for advanced features

---

**Questions? Check the README.md or review the code comments!**
