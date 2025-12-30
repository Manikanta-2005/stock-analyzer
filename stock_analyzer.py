import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import os

def fetch_stock_data(ticker, period="1mo"):
    stock = yf.Ticker(ticker)
    data = stock.history(period=period)
    if data.empty:
        raise ValueError(f"No data found for ticker {ticker}")
    return data

def analyze_stocks(ticker1, ticker2):
    data1 = fetch_stock_data(ticker1)
    data2 = fetch_stock_data(ticker2)

    returns1 = data1['Close'].pct_change()
    returns2 = data2['Close'].pct_change()

    volatility1 = returns1.std()
    volatility2 = returns2.std()
    correlation = returns1.corr(returns2)

    summary = {
        "Stock 1 Volatility": volatility1,
        "Stock 2 Volatility": volatility2,
        "Correlation": correlation
    }

    return data1, data2, summary

def plot_comparison(ticker1, ticker2, data1, data2):
    plt.figure(figsize=(10,5))
    plt.plot(data1['Close'], label=ticker1)
    plt.plot(data2['Close'], label=ticker2)
    plt.title("Stock Price Comparison (Last 30 Days)")
    plt.xlabel("Date")
    plt.ylabel("Closing Price")
    plt.legend()

    os.makedirs("output", exist_ok=True)
    plt.savefig("output/comparison_plot.png")
    plt.show()

if __name__ == "__main__":
    print("Stock Comparison & Volatility Analyzer")
    ticker1 = input("Enter first stock ticker (e.g., AAPL): ").upper()
    ticker2 = input("Enter second stock ticker (e.g., MSFT): ").upper()

    try:
        data1, data2, summary = analyze_stocks(ticker1, ticker2)
        plot_comparison(ticker1, ticker2, data1, data2)

        print("\nSummary:")
        for key, value in summary.items():
            print(f"{key}: {value:.4f}")

    except Exception as e:
        print("Error:", e)
