menu = {
    "Pizza": 200,
    "Burger": 100,
    "Sandwich": 80,
    "Pasta": 150
}

order = {}


for dish, price in menu.items():
    print(dish, ":", price)

n = int(input("How many different dishes do you want to order? "))

for i in range(n):

    dish = input("Enter dish name: ").capitalize()

    if dish in menu:
        quantity = int(input("Enter quantity: "))
        order[dish] = quantity
    else:
        print("Dish not available")



total = 0

for dish, quantity in order.items():

    amount = menu[dish] * quantity
    print(dish, "x", quantity, "=", amount)

    total = total + amount


print("Total Bill:", total)

order.clear()