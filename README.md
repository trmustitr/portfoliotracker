# 🏦 Portfolio Tracker - Yahoo Finance Edition

A comprehensive Python application to track, analyze, and visualize investment portfolios using real-time data from Yahoo Finance.

## Features

✨ **Core Features:**
- 📊 Pull live stock data from Yahoo Finance
- 💼 Create custom portfolios with multiple stocks
- 📈 Track portfolio performance over custom date ranges
- 📉 Visualize portfolio metrics and performance
- 📁 Export detailed reports to CSV
- 💾 Persistent portfolio storage

✨ **Analytics:**
- Total and daily returns calculation
- Maximum drawdown analysis
- Portfolio volatility (annualized)
- Sharpe ratio calculation
- Individual stock performance tracking
- Cumulative return tracking

## Installation

### 1. **Clone/Extract the Project**
```bash
cd portfolio_tracker
```

### 2. **Create Virtual Environment (Recommended)**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. **Install Dependencies**
```bash
pip install -r requirements.txt
```

## Quick Start

### Run Interactive Mode
```bash
python main.py
```

This launches an interactive menu where you can:
1. View your portfolio
2. Add/remove stocks
3. Analyze performance over date ranges
4. Export reports
5. Generate visualizations

### Run Demo Mode (Recommended First Time)
```bash
python main.py --demo
```

This automatically creates a sample portfolio with 7 tech stocks and generates visualizations for the past year.

## Usage Guide

### Interactive Menu Options

#### 1. **View Portfolio**
Displays your current portfolio composition with allocation percentages and dollar amounts.

#### 2. **Add Stock**
Add a stock to your portfolio:
- Enter stock symbol (e.g., `AAPL`, `MSFT`, `GOOGL`)
- Enter allocation percentage (e.g., `20` for 20%)

Example stocks:
- Tech: AAPL, MSFT, GOOGL, AMZN, NVDA, META
- Finance: JPM, BAC, GS, WFC
- Healthcare: JNJ, UNH, PFE, AbbV
- Retail: WMT, TGT, AMZN
- Energy: XOM, CVX, EOG

#### 3. **Remove Stock**
Remove a stock from your portfolio by entering its symbol.

#### 4. **Visualize Portfolio**
Generate comprehensive visualizations:
- Portfolio value over time
- Individual stock values
- Allocation pie chart
- Performance metrics (returns, volatility, Sharpe ratio)

Enter dates in `YYYY-MM-DD` format (e.g., `2024-01-01`)

#### 5. **Export Report**
Export portfolio data to CSV with:
- Daily closing prices for all holdings
- Daily returns
- Cumulative returns
- Total portfolio value over time

### Example Workflow

```
1. Run: python main.py
2. Add stocks:
   - AAPL (25%)
   - MSFT (20%)
   - GOOGL (20%)
   - AMZN (15%)
   - TSLA (20%)
3. View portfolio to confirm allocations
4. Visualize from 2023-01-01 to today
5. Review generated charts and metrics
6. Export report for further analysis
```

## Portfolio Details

- **Total Investment**: $10,000,000 (hypothetical)
- **Initial Allocation**: Based on your percentage inputs
- **Rebalancing**: Manual (add/remove stocks to adjust)
- **Data Source**: Yahoo Finance (real-time and historical)

## Output Files

The application automatically creates:
- `portfolio_data/` - Stores your portfolio configuration
- `portfolio_analysis_*.png` - Generated visualizations
- `portfolio_report_*.csv` - Exported data reports

## Metrics Explained

| Metric | Description |
|--------|-------------|
| **Total Return** | Percentage gain/loss from start to end date |
| **Max Drawdown** | Largest peak-to-trough decline |
| **Volatility** | Annualized standard deviation of returns |
| **Sharpe Ratio** | Risk-adjusted return (higher is better) |
| **Daily Return** | Day-over-day percentage change |

## Troubleshooting

### Issue: "Unable to find stock"
- Verify the stock symbol (check Yahoo Finance)
- Ensure internet connection is active
- Try with a major stock like AAPL

### Issue: Empty portfolio
- Add stocks using menu option 2
- Check `portfolio_data/my_portfolio.json`

### Issue: No data for date range
- Yahoo Finance may not have data before the IPO date
- Try a more recent date range
- Verify the date format: `YYYY-MM-DD`

### Issue: Matplotlib not displaying
- Interactive plots require a GUI environment
- On SSH/remote: Use plt.savefig() instead (already built-in)

## Advanced Features

### Custom Portfolio Names
Edit the code to use different portfolio names:
```python
tracker = PortfolioTracker("my_tech_stocks")
```

### Analyze Multiple Portfolios
Run multiple instances with different configurations.

### Batch Operations
Extend `main.py` to automate stock additions via CSV.

## API & Rate Limits

- **Yahoo Finance**: Unlimited for individual use
- **Data Frequency**: Daily OHLC (Open, High, Low, Close)
- **Historical Data**: Up to 20+ years available

## Performance Notes

- Initial data fetch takes 5-15 seconds (depending on date range)
- Visualization generation: 2-5 seconds
- Portfolio calculations: <1 second
- Subsequent runs use cached data

## Future Enhancements

- Real-time price monitoring
- Automatic dividend tracking
- Tax-loss harvesting analysis
- Sector-based analysis
- Risk factor modeling
- ML-based predictions
- Web dashboard (Flask/Streamlit)
- Email alerts
- Portfolio optimization (Efficient Frontier)

## Dependencies

| Library | Purpose |
|---------|---------|
| `yfinance` | Yahoo Finance data retrieval |
| `pandas` | Data manipulation & analysis |
| `numpy` | Numerical computations |
| `matplotlib` | Data visualization |
| `requests` | HTTP requests |

## License

Educational project (2024-2025)

## Disclaimer

⚠️ **This is a personal educational project for learning portfolio management concepts.**
- Not intended for real trading decisions
- Use real data at your own risk
- Past performance ≠ Future results
- Consult financial advisors for actual investing

---

**Happy Tracking! 🚀📈**
