"""
quick_start.py - Quick start guide with pre-configured examples
"""

from main import PortfolioTracker
from datetime import datetime, timedelta


def example_tech_portfolio():
    """Example: Technology-focused portfolio"""
    print("\n" + "="*60)
    print("🚀 TECH PORTFOLIO EXAMPLE")
    print("="*60)
    
    tracker = PortfolioTracker("tech_portfolio")
    tracker.total_investment = 10_000_000
    
    # Clear existing stocks
    tracker.portfolio["stocks"] = {}
    
    tech_stocks = {
        'AAPL': 20,   # Apple
        'MSFT': 18,   # Microsoft
        'GOOGL': 15,  # Google
        'NVDA': 15,   # Nvidia
        'AMZN': 12,   # Amazon
        'META': 12,   # Meta
        'TSLA': 8,    # Tesla
    }
    
    print("\n📌 Adding tech stocks...")
    for symbol, pct in tech_stocks.items():
        tracker.add_stock(symbol, pct)
    
    tracker.view_portfolio()
    
    # Analyze
    end_date = datetime.now().strftime('%Y-%m-%d')
    start_date = (datetime.now() - timedelta(days=180)).strftime('%Y-%m-%d')
    
    print(f"\n📊 Analyzing 6-month performance ({start_date} to {end_date})...")
    tracker.visualize_portfolio(start_date, end_date)
    tracker.export_report(start_date, end_date)


def example_dividend_portfolio():
    """Example: Dividend-focused portfolio"""
    print("\n" + "="*60)
    print("💰 DIVIDEND PORTFOLIO EXAMPLE")
    print("="*60)
    
    tracker = PortfolioTracker("dividend_portfolio")
    tracker.total_investment = 10_000_000
    
    tracker.portfolio["stocks"] = {}
    
    dividend_stocks = {
        'JNJ': 15,    # Johnson & Johnson
        'PG': 15,     # Procter & Gamble
        'KO': 12,     # Coca-Cola
        'PEP': 12,    # PepsiCo
        'MCD': 12,    # McDonald's
        'T': 15,      # AT&T
        'VZ': 15,     # Verizon
        'WMT': 4,     # Walmart
    }
    
    print("\n📌 Adding dividend stocks...")
    for symbol, pct in dividend_stocks.items():
        tracker.add_stock(symbol, pct)
    
    tracker.view_portfolio()
    
    # Analyze
    end_date = datetime.now().strftime('%Y-%m-%d')
    start_date = (datetime.now() - timedelta(days=365)).strftime('%Y-%m-%d')
    
    print(f"\n📊 Analyzing 1-year performance ({start_date} to {end_date})...")
    tracker.visualize_portfolio(start_date, end_date)
    tracker.export_report(start_date, end_date)


def example_balanced_portfolio():
    """Example: Balanced portfolio across sectors"""
    print("\n" + "="*60)
    print("⚖️ BALANCED PORTFOLIO EXAMPLE")
    print("="*60)
    
    tracker = PortfolioTracker("balanced_portfolio")
    tracker.total_investment = 10_000_000
    
    tracker.portfolio["stocks"] = {}
    
    balanced_stocks = {
        # Tech (30%)
        'AAPL': 12,
        'MSFT': 10,
        'GOOGL': 8,
        
        # Finance (25%)
        'JPM': 12,
        'BAC': 8,
        'GS': 5,
        
        # Healthcare (20%)
        'JNJ': 12,
        'UNH': 8,
        
        # Consumer (15%)
        'PG': 8,
        'WMT': 7,
        
        # Industrial (10%)
        'BA': 10,
    }
    
    print("\n📌 Adding balanced stocks...")
    for symbol, pct in balanced_stocks.items():
        tracker.add_stock(symbol, pct)
    
    tracker.view_portfolio()
    
    # Analyze
    end_date = datetime.now().strftime('%Y-%m-%d')
    start_date = (datetime.now() - timedelta(days=365)).strftime('%Y-%m-%d')
    
    print(f"\n📊 Analyzing 1-year performance ({start_date} to {end_date})...")
    tracker.visualize_portfolio(start_date, end_date)
    tracker.export_report(start_date, end_date)


def interactive_examples():
    """Interactive example selector"""
    print("\n" + "="*60)
    print("📚 PORTFOLIO EXAMPLES")
    print("="*60)
    print("\nChoose an example portfolio to run:")
    print("  1. Technology Portfolio")
    print("  2. Dividend Portfolio")
    print("  3. Balanced Portfolio")
    print("  4. Exit")
    
    choice = input("\nSelect (1-4): ").strip()
    
    if choice == '1':
        example_tech_portfolio()
    elif choice == '2':
        example_dividend_portfolio()
    elif choice == '3':
        example_balanced_portfolio()
    elif choice == '4':
        print("👋 Goodbye!")
    else:
        print("❌ Invalid choice")


if __name__ == "__main__":
    interactive_examples()
