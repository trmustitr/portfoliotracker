"""
utility.py - Helper functions for portfolio tracking
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import yfinance as yf


def get_stock_info(symbol):
    """Get basic information about a stock."""
    try:
        stock = yf.Ticker(symbol.upper())
        info = stock.info
        return {
            'symbol': symbol.upper(),
            'name': info.get('longName', 'N/A'),
            'sector': info.get('sector', 'N/A'),
            'industry': info.get('industry', 'N/A'),
            'market_cap': info.get('marketCap', 'N/A'),
            'pe_ratio': info.get('trailingPE', 'N/A'),
            'dividend_yield': info.get('dividendYield', 'N/A'),
            'current_price': info.get('regularMarketPrice', 'N/A')
        }
    except:
        return None


def suggest_allocation(stocks, strategy='equal'):
    """Suggest portfolio allocation based on strategy."""
    n = len(stocks)
    
    if strategy == 'equal':
        return {stock: 100/n for stock in stocks}
    
    elif strategy == 'cap_weighted':
        # Higher allocation to larger cap stocks
        caps = {}
        for stock in stocks:
            info = get_stock_info(stock)
            if info and info['market_cap'] != 'N/A':
                caps[stock] = info['market_cap']
        
        if not caps:
            return {stock: 100/n for stock in stocks}
        
        total = sum(caps.values())
        return {stock: (caps[stock]/total)*100 for stock in stocks}
    
    elif strategy == 'inverse_cap':
        # Higher allocation to smaller cap stocks
        caps = {}
        for stock in stocks:
            info = get_stock_info(stock)
            if info and info['market_cap'] != 'N/A':
                caps[stock] = info['market_cap']
        
        if not caps:
            return {stock: 100/n for stock in stocks}
        
        # Invert
        inv_caps = {stock: 1/cap if cap > 0 else 0 for stock, cap in caps.items()}
        total = sum(inv_caps.values())
        return {stock: (inv_caps[stock]/total)*100 for stock in stocks}
    
    return {stock: 100/n for stock in stocks}


def calculate_correlation_matrix(symbols, period_days=252):
    """Calculate correlation matrix for given stocks."""
    end_date = datetime.now().strftime('%Y-%m-%d')
    start_date = (datetime.now() - timedelta(days=period_days)).strftime('%Y-%m-%d')
    
    data = {}
    for symbol in symbols:
        try:
            stock_data = yf.download(symbol, start=start_date, end=end_date, progress=False)
            data[symbol] = stock_data['Close'].pct_change()
        except:
            pass
    
    df = pd.DataFrame(data)
    return df.corr()


def analyze_sector_exposure(portfolio_stocks):
    """Analyze sector exposure of portfolio."""
    sectors = {}
    for symbol in portfolio_stocks:
        info = get_stock_info(symbol)
        if info:
            sector = info['sector']
            sectors[sector] = sectors.get(sector, 0) + 1
    
    return sectors


def estimate_portfolio_var(portfolio_values, confidence=0.95):
    """Estimate Value at Risk (VaR) for portfolio."""
    returns = portfolio_values.pct_change().dropna()
    var = np.percentile(returns, (1 - confidence) * 100)
    return var


def get_historical_correlation(symbol1, symbol2, days=252):
    """Get correlation between two stocks."""
    end_date = datetime.now().strftime('%Y-%m-%d')
    start_date = (datetime.now() - timedelta(days=days)).strftime('%Y-%m-%d')
    
    try:
        data1 = yf.download(symbol1, start=start_date, end=end_date, progress=False)
        data2 = yf.download(symbol2, start=start_date, end=end_date, progress=False)
        
        returns1 = data1['Close'].pct_change()
        returns2 = data2['Close'].pct_change()
        
        return returns1.corr(returns2)
    except:
        return None


def portfolio_beta(portfolio_stocks, percentages, market_symbol='SPY'):
    """Calculate portfolio beta relative to market."""
    market_beta = 1.0  # Market has beta 1
    
    betas = {}
    end_date = datetime.now().strftime('%Y-%m-%d')
    start_date = (datetime.now() - timedelta(days=252)).strftime('%Y-%m-%d')
    
    market_data = yf.download(market_symbol, start=start_date, end=end_date, progress=False)
    market_returns = market_data['Close'].pct_change()
    
    portfolio_beta_val = 0
    
    for stock, pct in zip(portfolio_stocks, percentages):
        try:
            stock_data = yf.download(stock, start=start_date, end=end_date, progress=False)
            stock_returns = stock_data['Close'].pct_change()
            
            # Calculate beta using covariance
            covariance = stock_returns.cov(market_returns)
            market_variance = market_returns.var()
            beta = covariance / market_variance
            betas[stock] = beta
            
            portfolio_beta_val += (pct / 100) * beta
        except:
            pass
    
    return portfolio_beta_val


# Popular stock suggestions by sector
STOCK_SUGGESTIONS = {
    'Technology': ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA', 'META', 'TSLA', 'AVGO', 'CRM'],
    'Finance': ['JPM', 'BAC', 'GS', 'WFC', 'MS', 'SCHW', 'ICE', 'CBOE'],
    'Healthcare': ['JNJ', 'UNH', 'PFE', 'ABBV', 'LLY', 'MRK', 'ELI', 'GILD'],
    'Retail': ['WMT', 'AMZN', 'TGT', 'COST', 'LOW', 'HD', 'NKE', 'MCD'],
    'Energy': ['XOM', 'CVX', 'EOG', 'MPC', 'PSX', 'HES', 'APA'],
    'Industrial': ['BA', 'CAT', 'GE', 'MMM', 'ETN', 'ITW', 'LMT'],
    'Communication': ['T', 'VZ', 'TMUS', 'CHTR', 'COMCAST'],
    'Consumer': ['PG', 'KO', 'PEP', 'MDLZ', 'GIS', 'EL', 'ULTA'],
    'Utilities': ['NEE', 'DUK', 'SO', 'EXC', 'SRE', 'D'],
    'Real Estate': ['PLD', 'AMT', 'AON', 'DLR', 'EQIX', 'VICI']
}
