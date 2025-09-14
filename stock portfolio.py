stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 2800,
    "MSFT": 310,
    "AMZN": 135
}

total_investment = 0

print("Enter stock names and quantities. Type 'done' to finish.")

while True:
    stock = input("Stock name: ").upper()
    if stock == 'DONE':
        break
    if stock not in stock_prices:
        print("Stock not found.")
        continue
    quantity = input("Quantity: ")
    if not quantity.isdigit():
        print("Please enter a valid number.")
        continue
    total_investment += stock_prices[stock] * int(quantity)

print("Total investment value:", total_investment)
