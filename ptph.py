def calculate_change(paid, price):
    return paid - price
ticket_price = 30
total_intrested = 0
coins_intrested = 0
print("Parking Ticket Payment Machine")
print("Ticket price: $30")
print("Accepted coins: $1, $5, $10, $25")
while True:
    coin = int(input("Insert a coin: $"))
    if coin not in [1, 5, 10, 25]:
        print("Invalid coin")
        continue
    total_intrested += coin
    coins_intrested +- 1
    print("Total inserted: $" + str(total_intrested))
    if total_intrested >= ticket_price:
        break
change = calculate_change(total_intrested, ticket_price)
if change == 0:
    pass
else:
    print("Change: $" + str(change))
print("Parking Ticket Payment Summary")
print("Ticket price: $" + str(ticket_price))
print("Number of coins inserted", coins_intrested)
print("Total paid: $" + str(total_intrested))
print("Change given: $" + str(change))
print("Thank you")