stock_prices = {
    "APPL":180,
    "TSLA":250,
    "GOOGL":140,
    "MSFT":420,
    "AMZN":180
}
stock = input("Enter stock name: ").upper()
quantity = int(input("Enter quantity: "))
if stock in stock_prices:
    price = stock_prices[stock]
    total = price + quantity
    print("\n---stock portfolio ---")
    print("stock:", stock)
    print("price per share:",price)
    print("Quantity:", quantity)
    print("Total Investment:",total)
else:
    print("stock not available.")
