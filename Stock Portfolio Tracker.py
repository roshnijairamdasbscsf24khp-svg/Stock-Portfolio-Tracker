# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "AMZN": 160
}

total_investment = 0

print("📈 Stock Portfolio Tracker")

while True:
    stock_name = input("\nEnter stock name (or type 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("❌ Stock not available.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        stock_value = stock_prices[stock_name] * quantity
        total_investment += stock_value

        print(f"✅ {stock_name} Investment Value = ${stock_value}")

    except ValueError:
        print("❌ Please enter a valid number.")

print("\n💰 Total Investment Value = $", total_investment)

# Optional file saving
save = input("Do you want to save result to file? (yes/no): ").lower()

if save == "yes":
    with open("portfolio.txt", "w") as file:
        file.write(f"Total Investment Value = ${total_investment}")

    print("📁 Result saved in portfolio.txt")