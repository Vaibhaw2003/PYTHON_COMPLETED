import yfinance as yf

def track_stock_price(ticker):
    # Fetch stock data
    stock = yf.Ticker(ticker)
    
    # Get the most recent price
    current_price = stock.history(period="1d")["Close"].iloc[-1]
    
    return current_price

if __name__ == "__main__":
    # Example usage
    ticker_symbol = input("Enter the ticker symbol of the stock you want to track: ")
    price = track_stock_price(ticker_symbol)
    print("Current price of", ticker_symbol, "is:", price)
