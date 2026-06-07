# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

total_investment = 0

print("=== Stock Portfolio Tracker ===")

n = int(input("Enter number of stocks: "))

for i in range(n):
    stock = input("Enter stock name: ").upper()

    if stock in stock_prices:
        quantity = int(input("Enter quantity: "))
        value = stock_prices[stock] * quantity
        total_investment += value
        print(f"{stock}: {quantity} x ${stock_prices[stock]} = ${value}")
    else:
        print("Stock not found in price list.")

print("\nTotal Investment Value = $", total_investment)

save = input("Save result to file? (yes/no): ").lower()

if save == "yes":
    with open("portfolio.txt", "w") as file:
        file.write(f"Total Investment Value = ${total_investment}")
    print("Result saved to portfolio.txt")
