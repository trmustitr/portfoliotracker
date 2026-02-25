# PROJECT STRUCTURE & FILE OVERVIEW

## 📁 Directory Layout

```
portfolio_tracker/
├── main.py                 # Main application (interactive & demo modes)
├── quick_start.py          # Pre-configured example portfolios
├── utility.py              # Helper functions and utilities
├── test_installation.py    # Verification script
│
├── README.md               # Full documentation
├── GETTING_STARTED.md      # Step-by-step guide
├── PROJECT_STRUCTURE.md    # This file
│
├── requirements.txt        # Python dependencies
├── setup.bat               # Windows installation
├── setup.sh                # macOS/Linux installation
├── config.json             # Configuration template
│
├── .gitignore              # Git ignore patterns
│
└── portfolio_data/         # (Created at runtime)
    ├── my_portfolio.json
    ├── demo_portfolio.json
    └── ...
```

## 📄 File Descriptions

### Core Application Files

**main.py** (450+ lines)
- `PortfolioTracker` class - Main portfolio management
- `add_stock()` - Add stocks with allocation percentages
- `remove_stock()` - Remove stocks
- `fetch_portfolio_data()` - Download from Yahoo Finance
- `calculate_portfolio_value()` - Compute portfolio values over time
- `visualize_portfolio()` - Generate 4-panel charts
- `export_report()` - Export to CSV
- `interactive_menu()` - User interface
- `demo_mode()` - Automated example

**quick_start.py** (120+ lines)
- `example_tech_portfolio()` - Tech-heavy portfolio
- `example_dividend_portfolio()` - Dividend-focused
- `example_balanced_portfolio()` - Sector diversified
- `interactive_examples()` - Menu selector

**utility.py** (180+ lines)
- `get_stock_info()` - Retrieve stock metadata
- `suggest_allocation()` - Auto-calculate allocations
- `calculate_correlation_matrix()` - Stock correlations
- `analyze_sector_exposure()` - Sector analysis
- `estimate_portfolio_var()` - Value at Risk
- `portfolio_beta()` - Risk measurement
- `STOCK_SUGGESTIONS` - Dictionary of popular stocks

### Setup & Installation

**requirements.txt**
- Lists all Python package dependencies
- Versions locked for compatibility

**setup.bat** (Windows)
- Automated installation script
- Creates virtual environment
- Installs dependencies

**setup.sh** (macOS/Linux)
- Bash version of setup script
- Same functionality as .bat

**test_installation.py**
- Verifies Python version
- Tests all imports
- Checks internet connectivity
- Tests Yahoo Finance API
- Comprehensive system check

### Documentation

**README.md** (Full guide)
- Features overview
- Installation instructions
- Usage guide
- Metrics explanation
- Troubleshooting
- Future enhancements

**GETTING_STARTED.md** (Quick start)
- Step-by-step walkthrough
- First time usage guide
- Common stock symbols
- Output file explanations
- FAQ section
- Tips for success

**config.json** (Configuration)
- Template for portfolio settings
- Can be extended for custom configurations
- Stock allocations
- Visualization preferences

### Support Files

**.gitignore**
- Ignores Python cache
- Ignores CSV/PNG outputs
- Ignores virtual environment

## 🔄 Data Flow

```
User Input (main.py)
    ↓
PortfolioTracker Class
    ↓
Yahoo Finance (yfinance)
    ↓
Data Processing (pandas/numpy)
    ↓
Visualization (matplotlib)
    ↓
Output (PNG + CSV)
```

## 📊 Feature Matrix

| Feature | File | Function |
|---------|------|----------|
| Portfolio Management | main.py | PortfolioTracker |
| Data Retrieval | main.py | fetch_portfolio_data() |
| Calculations | main.py | calculate_portfolio_value() |
| Visualization | main.py | visualize_portfolio() |
| Reporting | main.py | export_report() |
| Utilities | utility.py | Various helpers |
| Examples | quick_start.py | Pre-built portfolios |
| Testing | test_installation.py | Verification |

## 🎯 Usage Paths

### Path 1: First Time (Setup)
```
1. Run: setup.bat / setup.sh
2. Run: test_installation.py
3. Run: python main.py --demo
```

### Path 2: Interactive Use
```
1. Activate venv
2. Run: python main.py
3. Menu-driven interface
```

### Path 3: Quick Examples
```
1. Activate venv
2. Run: python quick_start.py
3. Select example
4. View results
```

## 💾 Data Files Created

### At Runtime

**portfolio_data/my_portfolio.json**
```json
{
  "stocks": {
    "AAPL": 25,
    "MSFT": 20,
    ...
  }
}
```

**portfolio_analysis_20250225_120345.png**
- 4-panel chart with metrics
- 300 DPI high-quality
- Timestamped filename

**portfolio_report_20250225_120345.csv**
- Daily data export
- Returns calculations
- Cumulative metrics

## 🔌 External Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| yfinance | 0.2.32 | Yahoo Finance API |
| pandas | 2.0.3 | Data manipulation |
| numpy | 1.24.3 | Math operations |
| matplotlib | 3.7.2 | Charts/plots |
| requests | 2.31.0 | HTTP requests |

## 🚀 Quick Commands

```bash
# Setup
setup.bat / bash setup.sh

# Verify installation
python test_installation.py

# Interactive mode
python main.py

# Demo mode
python main.py --demo

# Examples
python quick_start.py

# Activate environment (future runs)
# Windows
venv\Scripts\activate.bat
# macOS/Linux
source venv/bin/activate
```

## 📈 Portfolio Capabilities

- **Stocks Supported**: Unlimited (any Yahoo Finance ticker)
- **Date Range**: Any historical date to present
- **Allocation Methods**: Manual percentages
- **Investment Amount**: $10M (configurable in code)
- **Analysis Period**: 1 day to 20+ years
- **Export Format**: CSV
- **Visualization**: PNG (4-panel charts)

## 🔐 Data Security

- ✓ Data stored locally in JSON
- ✓ No credentials required
- ✓ Yahoo Finance public API only
- ✓ No data uploaded to servers
- ✓ Portfolio data saved locally

## 📝 Extensibility

Users can extend by:
- Adding more stocks programmatically
- Creating custom allocation strategies
- Implementing automatic rebalancing
- Adding ML predictions
- Building web interface
- Adding notification system
- Email report generation
- Real-time price alerts

---

**Last Updated**: February 2025
**Python Version**: 3.8+
**Status**: Ready to use
