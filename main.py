#!/usr/bin/env python3
"""
Portfolio Tracker Application
A comprehensive tool to track and analyze investment portfolios using Yahoo Finance data.
"""

import os
import json
import sys
from datetime import datetime, timedelta
import pandas as pd
import yfinance as yf
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path


class PortfolioTracker:
    """Main class for managing and tracking investment portfolios."""
    
    def __init__(self, portfolio_name="my_portfolio"):
        self.portfolio_name = portfolio_name
        self.data_dir = Path("portfolio_data")
        self.data_dir.mkdir(exist_ok=True)
        self.portfolio_file = self.data_dir / f"{portfolio_name}.json"
        self.portfolio = self._load_portfolio()
        self.total_investment = 10_000_000  # $10 million
        
    def _load_portfolio(self):
        """Load portfolio from JSON file if it exists."""
        if self.portfolio_file.exists():
            with open(self.portfolio_file, 'r') as f:
                return json.load(f)
        return {"stocks": {}}
    
    def _save_portfolio(self):
        """Save portfolio to JSON file."""
        with open(self.portfolio_file, 'w') as f:
            json.dump(self.portfolio, f, indent=2)
    
    def add_stock(self, symbol, percentage):
        """Add a stock to the portfolio with a percentage allocation."""
        if not 0 < percentage <= 100:
            print(f"❌ Percentage must be between 0 and 100. Got {percentage}")
            return False
        
        # Verify stock exists on Yahoo Finance
        try:
            stock = yf.Ticker(symbol.upper())
            info = stock.info
            if 'regularMarketPrice' not in info:
                print(f"❌ Unable to find stock: {symbol}. Please check the symbol.")
                return False
        except Exception as e:
            print(f"❌ Error verifying stock {symbol}: {str(e)}")
            return False
        
        self.portfolio["stocks"][symbol.upper()] = percentage
        self._save_portfolio()
        allocation = (percentage / 100) * self.total_investment
        print(f"✓ Added {symbol} ({percentage}%) - Allocation: ${allocation:,.2f}")
        return True
    
    def remove_stock(self, symbol):
        """Remove a stock from the portfolio."""
        if symbol.upper() in self.portfolio["stocks"]:
            del self.portfolio["stocks"][symbol.upper()]
            self._save_portfolio()
            print(f"✓ Removed {symbol} from portfolio")
            return True
        print(f"❌ Stock {symbol} not found in portfolio")
        return False
    
    def view_portfolio(self):
        """Display current portfolio composition."""
        if not self.portfolio["stocks"]:
            print("📊 Portfolio is empty. Add stocks first.")
            return
        
        print("\n" + "="*60)
        print(f"📊 PORTFOLIO: {self.portfolio_name.upper()}")
        print("="*60)
        total_pct = sum(self.portfolio["stocks"].values())
        
        for symbol, percentage in sorted(self.portfolio["stocks"].items()):
            allocation = (percentage / 100) * self.total_investment
            print(f"  {symbol:<8} | {percentage:>6.2f}% | ${allocation:>15,.2f}")
        
        print("-"*60)
        print(f"  {'TOTAL':<8} | {total_pct:>6.2f}% | ${self.total_investment:>15,.2f}")
        print("="*60 + "\n")
    
    def fetch_portfolio_data(self, start_date, end_date):
        """Fetch historical data for all stocks in the portfolio."""
        if not self.portfolio["stocks"]:
            print("❌ Portfolio is empty. Add stocks first.")
            return None
        
        print(f"\n📥 Fetching data from {start_date} to {end_date}...")
        
        data = {}
        for symbol in self.portfolio["stocks"].keys():
            try:
                stock_data = yf.download(
                    symbol,
                    start=start_date,
                    end=end_date,
                    progress=False
                )
                # Handle both Series and DataFrame returns from yfinance
                if isinstance(stock_data, pd.DataFrame):
                    data[symbol] = stock_data['Close']
                else:
                    # If it's a Series, rename it to the symbol
                    data[symbol] = stock_data
                print(f"  ✓ {symbol}")
            except Exception as e:
                print(f"  ❌ Error fetching {symbol}: {str(e)}")
        
        if not data:
            return None
        
        # Create DataFrame ensuring all data has proper index
        df = pd.concat(data, axis=1, keys=data.keys())
        df.columns = list(data.keys())
        return df
    
    def calculate_portfolio_value(self, df):
        """Calculate portfolio value over time based on allocations."""
        portfolio_value = pd.DataFrame(index=df.index)
        
        for symbol, percentage in self.portfolio["stocks"].items():
            if symbol in df.columns:
                # Get current price on the first date to calculate shares
                first_price = df[symbol].iloc[0]
                allocation = (percentage / 100) * self.total_investment
                shares = allocation / first_price
                
                # Calculate value over time
                portfolio_value[symbol] = df[symbol] * shares
        
        portfolio_value['Total'] = portfolio_value.sum(axis=1)
        return portfolio_value
    
    def visualize_portfolio(self, start_date, end_date):
        """Visualize portfolio performance over time."""
        df = self.fetch_portfolio_data(start_date, end_date)
        if df is None:
            return
        
        portfolio_value = self.calculate_portfolio_value(df)
        
        # Create figure with subplots
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        fig.suptitle(f'Portfolio Analysis: {start_date} to {end_date}', 
                     fontsize=16, fontweight='bold')
        
        # 1. Portfolio value over time
        ax1 = axes[0, 0]
        ax1.plot(portfolio_value.index, portfolio_value['Total'], 
                linewidth=2.5, color='#2E86AB', label='Total Portfolio')
        ax1.fill_between(portfolio_value.index, portfolio_value['Total'], 
                        alpha=0.3, color='#2E86AB')
        ax1.set_title('Portfolio Total Value Over Time', fontweight='bold')
        ax1.set_ylabel('Value ($)', fontweight='bold')
        ax1.grid(True, alpha=0.3)
        ax1.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1e6:.1f}M'))
        
        # 2. Individual stock allocation over time
        ax2 = axes[0, 1]
        for symbol in self.portfolio["stocks"].keys():
            if symbol in portfolio_value.columns and symbol != 'Total':
                ax2.plot(portfolio_value.index, portfolio_value[symbol], 
                        label=symbol, linewidth=2)
        ax2.set_title('Individual Stock Values Over Time', fontweight='bold')
        ax2.set_ylabel('Value ($)', fontweight='bold')
        ax2.legend(loc='best')
        ax2.grid(True, alpha=0.3)
        ax2.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1e6:.2f}M'))
        
        # 3. Portfolio allocation (pie chart)
        ax3 = axes[1, 0]
        allocations = list(self.portfolio["stocks"].values())
        symbols = list(self.portfolio["stocks"].keys())
        colors = plt.cm.Set3(np.linspace(0, 1, len(symbols)))
        wedges, texts, autotexts = ax3.pie(allocations, labels=symbols, autopct='%1.1f%%',
                                           colors=colors, startangle=90)
        ax3.set_title('Portfolio Allocation', fontweight='bold')
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
        
        # 4. Performance metrics
        ax4 = axes[1, 1]
        ax4.axis('off')
        
        # Calculate metrics
        initial_value = portfolio_value['Total'].iloc[0]
        final_value = portfolio_value['Total'].iloc[-1]
        total_return = ((final_value - initial_value) / initial_value) * 100
        max_value = portfolio_value['Total'].max()
        min_value = portfolio_value['Total'].min()
        max_drawdown = ((min_value - max_value) / max_value) * 100
        daily_returns = portfolio_value['Total'].pct_change()
        volatility = daily_returns.std() * np.sqrt(252) * 100  # Annualized
        sharpe_ratio = (daily_returns.mean() * 252 / (daily_returns.std() * np.sqrt(252)))
        
        metrics_text = f"""
        PERFORMANCE METRICS
        {'='*40}
        Initial Value:        ${initial_value:>15,.2f}
        Final Value:          ${final_value:>15,.2f}
        Total Return:         {total_return:>15.2f}%
        
        Max Value:            ${max_value:>15,.2f}
        Min Value:            ${min_value:>15,.2f}
        Max Drawdown:         {max_drawdown:>15.2f}%
        
        Volatility (Annual):  {volatility:>15.2f}%
        Sharpe Ratio:         {sharpe_ratio:>15.2f}
        
        Days Analyzed:        {len(portfolio_value):>15}
        """
        
        ax4.text(0.1, 0.9, metrics_text, transform=ax4.transAxes,
                fontfamily='monospace', fontsize=10, verticalalignment='top',
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.3))
        
        plt.tight_layout()
        output_file = f"portfolio_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        plt.savefig(output_file, dpi=300, bbox_inches='tight')
        print(f"✓ Chart saved as: {output_file}")
        # plt.show()  # Commented out for CLI/headless usage
        plt.close()
    
    def export_report(self, start_date, end_date):
        """Export portfolio analysis report to CSV."""
        df = self.fetch_portfolio_data(start_date, end_date)
        if df is None:
            return
        
        portfolio_value = self.calculate_portfolio_value(df)
        
        # Add daily returns and other metrics
        portfolio_value['Daily Return %'] = portfolio_value['Total'].pct_change() * 100
        portfolio_value['Cumulative Return %'] = (
            (portfolio_value['Total'] / portfolio_value['Total'].iloc[0]) - 1
        ) * 100
        
        output_file = f"portfolio_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        portfolio_value.to_csv(output_file)
        print(f"✓ Report exported to: {output_file}")


def interactive_menu():
    """Interactive menu for the portfolio tracker."""
    print("\n" + "="*60)
    print("🏦 PORTFOLIO TRACKER - YAHOO FINANCE INTEGRATION")
    print("="*60)
    
    tracker = PortfolioTracker("my_portfolio")
    
    while True:
        print("\n📋 MENU:")
        print("  1. View Portfolio")
        print("  2. Add Stock")
        print("  3. Remove Stock")
        print("  4. Visualize Portfolio (Date Range)")
        print("  5. Export Report")
        print("  6. Exit")
        
        choice = input("\nSelect option (1-6): ").strip()
        
        if choice == '1':
            tracker.view_portfolio()
        
        elif choice == '2':
            symbol = input("Enter stock symbol (e.g., AAPL): ").strip().upper()
            try:
                percentage = float(input("Enter allocation percentage (0-100): ").strip())
                tracker.add_stock(symbol, percentage)
            except ValueError:
                print("❌ Invalid percentage. Please enter a number.")
        
        elif choice == '3':
            symbol = input("Enter stock symbol to remove: ").strip().upper()
            tracker.remove_stock(symbol)
        
        elif choice == '4':
            print("\nEnter date range (format: YYYY-MM-DD)")
            start_date = input("Start date: ").strip()
            end_date = input("End date: ").strip()
            try:
                datetime.strptime(start_date, '%Y-%m-%d')
                datetime.strptime(end_date, '%Y-%m-%d')
                tracker.visualize_portfolio(start_date, end_date)
            except ValueError:
                print("❌ Invalid date format. Use YYYY-MM-DD")
        
        elif choice == '5':
            print("\nEnter date range for report (format: YYYY-MM-DD)")
            start_date = input("Start date: ").strip()
            end_date = input("End date: ").strip()
            try:
                datetime.strptime(start_date, '%Y-%m-%d')
                datetime.strptime(end_date, '%Y-%m-%d')
                tracker.export_report(start_date, end_date)
            except ValueError:
                print("❌ Invalid date format. Use YYYY-MM-DD")
        
        elif choice == '6':
            print("👋 Goodbye!")
            break
        
        else:
            print("❌ Invalid option. Please select 1-6.")


def demo_mode():
    """Run a demo with example stocks and visualization."""
    print("\n" + "="*60)
    print("🏦 PORTFOLIO TRACKER - DEMO MODE")
    print("="*60)
    
    tracker = PortfolioTracker("demo_portfolio")
    
    # Add example stocks
    print("\n📌 Setting up demo portfolio with 7 stocks...")
    stocks = {
        'AAPL': 20,
        'MSFT': 18,
        'GOOGL': 15,
        'AMZN': 15,
        'TSLA': 12,
        'META': 10,
        'NVDA': 10
    }
    
    # Check if stocks already in portfolio
    if not tracker.portfolio["stocks"]:
        for symbol, percentage in stocks.items():
            tracker.add_stock(symbol, percentage)
        tracker.view_portfolio()
    else:
        print("✓ Demo portfolio already loaded")
        tracker.view_portfolio()
    
    # Set date range (last 1 year)
    end_date = datetime.now().strftime('%Y-%m-%d')
    start_date = (datetime.now() - timedelta(days=365)).strftime('%Y-%m-%d')
    
    print(f"\n📊 Analyzing portfolio from {start_date} to {end_date}...")
    tracker.visualize_portfolio(start_date, end_date)
    
    # Export report
    tracker.export_report(start_date, end_date)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == '--demo':
        demo_mode()
    else:
        interactive_menu()
