# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 2800,
    "MSFT": 320,
    "AMZN": 140
}

portfolio = {}
total_value = 0

print("Welcome to the Stock Portfolio Tracker!\n")

# User input for stock quantities
for stock in stock_prices:
    quantity = int(input(f"Enter quantity for {stock}: "))
    portfolio[stock] = quantity
    total_value += stock_prices[stock] * quantity

# Display results
print("\nYour Portfolio Summary:")
for stock, quantity in portfolio.items():
    print(f"{stock}: {quantity} shares @ ${stock_prices[stock]} each")

print(f"\nTotal Investment Value: ${total_value}")

# Optional file saving
save_option = input("\nDo you want to save results to a file? (yes/no): ").lower()
if save_option == "yes":
    with open("portfolio_summary.txt", "w") as file:
        file.write("Stock Portfolio Summary\n")
        file.write("-----------------------\n")
        for stock, quantity in portfolio.items():
            file.write(f"{stock}: {quantity} shares @ ${stock_prices[stock]} each\n")
        file.write(f"\nTotal Investment Value: ${total_value}\n")
    print("Results saved to portfolio_summary.txt")
