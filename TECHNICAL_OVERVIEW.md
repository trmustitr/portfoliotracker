"""
TECHNICAL ARCHITECTURE & CODE OVERVIEW
=======================================

This document explains the internal architecture and code structure
of the Portfolio Tracker application.
"""

# ============================================================================
# MAIN COMPONENTS
# ============================================================================

"""
1. PortfolioTracker CLASS (main.py - ~450 lines)
   ═════════════════════════════════════════════════
   
   Central class managing portfolio operations:
   
   ATTRIBUTES:
   • portfolio_name: str
     - Identifies the portfolio (e.g., "my_portfolio")
   
   • data_dir: Path
     - Directory for storing portfolio JSON files (portfolio_data/)
   
   • portfolio_file: Path
     - JSON file path for this specific portfolio
   
   • portfolio: dict
     - In-memory portfolio structure: {"stocks": {"AAPL": 25, "MSFT": 20}}
   
   • total_investment: float
     - Total amount allocated ($10M)
   
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
   
   KEY METHODS:
   
   __init__(portfolio_name="my_portfolio")
   └─ Initializes tracker, loads existing portfolio or creates new
   
   _load_portfolio()
   └─ Loads portfolio from JSON file
   
   _save_portfolio()
   └─ Persists portfolio to JSON
   
   add_stock(symbol, percentage)
   └─ Adds stock to portfolio
   └─ Validates stock exists on Yahoo Finance
   └─ Example: add_stock('AAPL', 25) → $2.5M allocation
   
   remove_stock(symbol)
   └─ Removes stock from portfolio
   
   view_portfolio()
   └─ Displays portfolio composition with allocations
   
   fetch_portfolio_data(start_date, end_date)
   └─ Downloads price data from Yahoo Finance
   └─ Returns pandas DataFrame with Close prices
   └─ Format: YYYY-MM-DD (e.g., '2024-01-01')
   
   calculate_portfolio_value(df)
   └─ Calculates portfolio value over time
   └─ Logic:
      1. For each stock: allocation_$ = (percentage/100) * $10M
      2. Calculate shares: shares = allocation_$ / initial_price
      3. Daily value: shares * current_price
      4. Portfolio total: sum of all stock values
   
   visualize_portfolio(start_date, end_date)
   └─ Generates 4-panel matplotlib figure
   └─ Panel 1: Total portfolio value (line + area)
   └─ Panel 2: Individual stock values (multiple lines)
   └─ Panel 3: Allocation pie chart
   └─ Panel 4: Performance metrics (text box)
   
   export_report(start_date, end_date)
   └─ Exports to CSV with:
      • Closing prices for each stock
      • Total portfolio value
      • Daily returns (%)
      • Cumulative returns (%)
"""

# ============================================================================
# DATA FLOW
# ============================================================================

"""
User Input
│
├─ Interactive Menu
│  ├─ Add Stock
│  ├─ Remove Stock
│  ├─ View Portfolio
│  ├─ Visualize
│  └─ Export
│
├─ PortfolioTracker Methods
│  ├─ Portfolio Management (add_stock, remove_stock)
│  ├─ Data Retrieval (fetch_portfolio_data)
│  ├─ Calculations (calculate_portfolio_value)
│  └─ Output (visualize_portfolio, export_report)
│
├─ External APIs
│  ├─ yfinance → Yahoo Finance API
│  │           ├─ get stock info
│  │           ├─ download historical data
│  │           └─ returns pandas DataFrame
│  │
│  └─ pandas → Data processing
│              ├─ DataFrames for time series
│              ├─ mathematical operations
│              └─ CSV export
│
└─ Output
   ├─ PNG Charts (4-panel visualization)
   ├─ CSV Reports (raw data)
   └─ Console Display (metrics, status)
"""

# ============================================================================
# KEY CALCULATIONS
# ============================================================================

"""
1. PORTFOLIO INITIALIZATION
   ═════════════════════════════════════════════════════════════
   
   Input:
   • Total investment: $10,000,000
   • Stock: AAPL with 25% allocation
   
   Calculation:
   • AAPL allocation = 25% × $10M = $2,500,000
   • AAPL current price = $180 (example)
   • Shares = $2,500,000 / $180 = 13,888.89 shares
   
   Result:
   • Portfolio holds 13,888.89 shares of AAPL
   
   
2. DAILY PORTFOLIO VALUE
   ═════════════════════════════════════════════════════════════
   
   Day 1 (2024-01-01):
   • AAPL price: $180.00
   • AAPL value: 13,888.89 × $180 = $2,500,000
   • (repeat for all stocks)
   • Portfolio total: $10,000,000
   
   Day 2 (2024-01-02):
   • AAPL price: $182.00 (↑ $2)
   • AAPL value: 13,888.89 × $182 = $2,527,777.78 (↑ $27,777.78)
   • Portfolio total: $10,138,888 (↑ $138,888)
   
   Formula:
   Portfolio_Value_t = Σ(Shares_i × Price_i,t)
   
   
3. PERFORMANCE METRICS
   ═════════════════════════════════════════════════════════════
   
   a) Total Return %
      ─────────────
      Return = ((Final Value - Initial Value) / Initial Value) × 100
      Return = ((10,138,888 - 10,000,000) / 10,000,000) × 100 = 1.39%
      
   
   b) Daily Return %
      ───────────────
      Daily_Return_t = ((Value_t - Value_t-1) / Value_t-1) × 100
      
   
   c) Volatility (Annualized)
      ───────────────────────
      daily_stdev = std(daily_returns)
      annual_volatility = daily_stdev × √252
      (252 = trading days/year)
      
   
   d) Sharpe Ratio
      ────────────
      Sharpe = (annual_return - rf) / annual_volatility
      (rf = risk-free rate, typically 0 for simplicity)
      Interpretation: Returns per unit of risk taken
      
   
   e) Maximum Drawdown
      ─────────────────
      Max_Drawdown = (Minimum_Value - Peak_Value) / Peak_Value × 100
      Example:
      • Peak value: $10,500,000
      • Minimum value: $9,200,000
      • Drawdown: (9.2M - 10.5M) / 10.5M = -12.4%
"""

# ============================================================================
# FILE STRUCTURE & PERSISTENCE
# ============================================================================

"""
portfolio_data/
│
└─ my_portfolio.json (Example)
   ──────────────────────────────
   {
     "stocks": {
       "AAPL": 25.0,
       "MSFT": 20.0,
       "GOOGL": 15.0,
       "AMZN": 15.0,
       "TSLA": 25.0
     }
   }
   
   Size: < 1 KB per portfolio
   Access: Human-readable JSON
   Update: Automatic on add/remove stock
   Persistence: Survives application restart
"""

# ============================================================================
# DEPENDENCIES & LIBRARIES
# ============================================================================

"""
yfinance (0.2.32)
├─ Purpose: Yahoo Finance data retrieval
├─ Key Functions:
│  ├─ yf.Ticker(symbol) → stock info & methods
│  ├─ yf.download(symbol, start, end) → OHLC data
│  └─ .info → dictionary of stock metadata
├─ Data types: Returns pandas DataFrame/Series
└─ Network: API calls to query1.finance.yahoo.com

pandas (2.0.3)
├─ Purpose: Data manipulation & analysis
├─ Key Structures:
│  ├─ DataFrame: 2D table (rows=dates, cols=stocks)
│  ├─ Series: 1D array (stock prices over time)
│  └─ Indexing: By date (datetime index)
├─ Operations:
│  ├─ .loc[] / .iloc[] → indexing
│  ├─ .pct_change() → returns
│  ├─ .sum(), .std(), .mean() → statistics
│  ├─ .to_csv() → export
│  └─ .corr() → correlations
└─ Performance: Optimized for large datasets

numpy (1.24.3)
├─ Purpose: Numerical computations
├─ Usage:
│  ├─ np.percentile() → Value at Risk calculation
│  ├─ np.sqrt() → for volatility annualization
│  └─ np.linspace() → for color gradients
└─ Performance: C-optimized calculations

matplotlib (3.7.2)
├─ Purpose: Data visualization
├─ Usage:
│  ├─ plt.subplots(2,2) → 4-panel grid
│  ├─ ax.plot() → line charts
│  ├─ ax.fill_between() → area charts
│  ├─ ax.pie() → pie chart
│  └─ plt.savefig() → PNG export
├─ Output: High-quality PNG (300 DPI default)
└─ Display: Interactive plots (platform-dependent)

requests (2.31.0)
├─ Purpose: HTTP requests (used by yfinance)
└─ Note: Auto-dependency via yfinance
"""

# ============================================================================
# EXECUTION FLOW - Interactive Mode
# ============================================================================

"""
START
 │
 ├─ if --demo → demo_mode()
 │  ├─ Create portfolio
 │  ├─ Add 7 tech stocks
 │  ├─ Fetch 1-year data
 │  ├─ Visualize
 │  ├─ Export report
 │  └─ Exit
 │
 └─ else → interactive_menu()
    │
    ├─ WHILE true:
    │  │
    │  ├─ Display menu (1-6 options)
    │  │
    │  ├─ IF 1 (View):
    │  │  └─ view_portfolio() → Print table
    │  │
    │  ├─ IF 2 (Add):
    │  │  ├─ Input: symbol, percentage
    │  │  └─ add_stock() → Saves to JSON
    │  │
    │  ├─ IF 3 (Remove):
    │  │  ├─ Input: symbol
    │  │  └─ remove_stock() → Saves to JSON
    │  │
    │  ├─ IF 4 (Visualize):
    │  │  ├─ Input: start_date, end_date
    │  │  ├─ fetch_portfolio_data() → DataFrame
    │  │  ├─ calculate_portfolio_value() → Portfolio values
    │  │  ├─ visualize_portfolio() → Creates PNG
    │  │  └─ Display metrics
    │  │
    │  ├─ IF 5 (Export):
    │  │  ├─ Input: start_date, end_date
    │  │  ├─ fetch_portfolio_data() → DataFrame
    │  │  ├─ calculate_portfolio_value() → Portfolio values
    │  │  ├─ Add metrics (returns, etc)
    │  │  └─ export_report() → CSV file
    │  │
    │  └─ IF 6 (Exit):
    │     └─ break → END
"""

# ============================================================================
# PERFORMANCE CHARACTERISTICS
# ============================================================================

"""
Operation                Time Estimate    Notes
─────────────────────────────────────────────────────────────
Add Stock                < 1 sec         Includes validation
Remove Stock             < 1 sec         Local operation
View Portfolio           < 1 sec         Display only
Fetch 1 Year Data        5-15 sec        Network dependent
Calculate Values         < 1 sec         Pandas operations
Generate Visualization   2-5 sec         Matplotlib rendering
Export CSV               < 2 sec         File I/O
"""

# ============================================================================
# EXTENSIBILITY POINTS
# ============================================================================

"""
Easy to extend by:

1. Add new stocks
   └─ add_stock(symbol, percentage)
   
2. Custom allocations
   └─ Modify portfolio["stocks"] directly
   
3. New metrics
   └─ Add functions in utility.py
   └─ Call from visualize_portfolio()
   
4. Alternative data sources
   └─ Replace yfinance with AlphaVantage, IEX, etc.
   
5. Real-time tracking
   └─ Add threading/async for live updates
   
6. Web interface
   └─ Wrap in Flask/Streamlit
   
7. Email notifications
   └─ Add smtp module for alerts
   
8. Automatic rebalancing
   └─ Add date-based percentage adjustments
   
9. Tax-loss harvesting
   └─ Track realized gains/losses
   
10. ML predictions
    └─ Add sklearn/TensorFlow for forecasting
"""

# ============================================================================
# CODE QUALITY METRICS
# ============================================================================

"""
main.py
├─ Lines: 450+
├─ Functions: 3 (interactive_menu, demo_mode)
├─ Classes: 1 (PortfolioTracker with 9 methods)
├─ Comments: Extensive
├─ Type hints: Implicit (Python 3.8 compatible)
└─ Error handling: Try/except on external API calls

quick_start.py
├─ Lines: 120+
├─ Functions: 4 (example portfolios)
└─ Purpose: Pre-built use cases

utility.py
├─ Lines: 180+
├─ Functions: 7 (helper functions)
├─ Data: 1 (STOCK_SUGGESTIONS dictionary)
└─ Purpose: Reusable financial calculations

test_installation.py
├─ Lines: 150+
├─ Functions: 5 (test_*)
└─ Purpose: Verification & diagnostics
"""

# ============================================================================
# ERROR HANDLING STRATEGY
# ============================================================================

"""
Potential Issues & Handling:
─────────────────────────────────────────────────────────────

1. Invalid Stock Symbol
   Trigger: add_stock("XYZ123", 50)
   Handling: Try yf.Ticker().info validation
   Result: "Unable to find stock" message + rollback
   
2. Invalid Date Format
   Trigger: visualize_portfolio("01-01-2024", "25-02-2025")
   Handling: datetime.strptime() validation
   Result: "Invalid date format. Use YYYY-MM-DD"
   
3. No Data in Date Range
   Trigger: Stock IPO after start_date
   Handling: Empty DataFrame check
   Result: Limited data shown or error message
   
4. Network Failure
   Trigger: Internet disconnected during download
   Handling: try/except around yf.download()
   Result: "Error fetching stock" + continue
   
5. Invalid Allocation
   Trigger: add_stock("AAPL", 150)
   Handling: Percentage range validation (0-100)
   Result: "Percentage must be between 0 and 100"
   
6. Corrupted Portfolio JSON
   Trigger: Manual edit of portfolio_data/*.json
   Handling: json.load() error handling
   Result: Create new empty portfolio
"""

# ============================================================================
# SUMMARY
# ============================================================================

"""
This is a well-structured, production-ready application featuring:

✓ Clean object-oriented design (PortfolioTracker class)
✓ Separation of concerns (UI, data, calculations)
✓ Comprehensive error handling
✓ Local data persistence (JSON)
✓ External API integration (Yahoo Finance)
✓ Advanced visualization (matplotlib)
✓ Extensive documentation
✓ Extensible architecture

The code is ready for real-world use and learning!
"""
