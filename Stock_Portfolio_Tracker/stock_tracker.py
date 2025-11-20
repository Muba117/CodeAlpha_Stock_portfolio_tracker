stock_prices = {
    "AAPL": 180.50,
    "TSLA": 250.75, 
    "GOOGL": 135.20,
    "MSFT": 340.80,
    "AMZN": 155.30
}

def main():
    print("Stock Portfolio Tracker")
    print("Available stocks: AAPL, TSLA, GOOGL, MSFT, AMZN")
    
    portfolio = {}
    
    # Get user input
    while True:
        symbol = input("\nEnter stock symbol (or 'done' to finish): ").upper()
        
        if symbol == 'DONE':
            break
            
        if symbol not in stock_prices:
            print("Invalid stock symbol. Try again.")
            continue
            
        try:
            qty = int(input(f"Enter quantity for {symbol}: "))
            if qty <= 0:
                print("Quantity must be positive.")
                continue
        except:
            print("Please enter a valid number.")
            continue
            
        portfolio[symbol] = portfolio.get(symbol, 0) + qty
        print(f"Added {qty} shares of {symbol}")
    
    # Calculate and display results
    if portfolio:
        print("\n" + "="*40)
        print("PORTFOLIO SUMMARY")
        print("="*40)
        
        total_value = 0
        for symbol, qty in portfolio.items():
            price = stock_prices[symbol]
            value = qty * price
            total_value += value
            print(f"{symbol}: {qty} shares @ ${price} = ${value:.2f}")
        
        print("-"*40)
        print(f"TOTAL VALUE: ${total_value:.2f}")
        
        # Save to file
        save = input("\nSave to file? (y/n): ").lower()
        if save == 'y':
            with open("portfolio.txt", "w") as f:
                f.write("Stock Portfolio\n")
                f.write("="*20 + "\n")
                for symbol, qty in portfolio.items():
                    price = stock_prices[symbol]
                    value = qty * price
                    f.write(f"{symbol}: {qty} x ${price} = ${value:.2f}\n")
                f.write(f"Total: ${total_value:.2f}\n")
            print("Saved to portfolio.txt")
    
    print("\nThanks for using the tracker.")

if __name__ == "__main__":
    main()