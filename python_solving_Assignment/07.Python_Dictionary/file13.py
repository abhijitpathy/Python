products = {
    "Pen": 25,
    "Notebook": 5,
    "Bag": 8,
    "Bottle": 15,
    "Pencil": 3
}

total = 0

print("Low Stock Products:")

for name, stock in products.items():

    if stock < 10:
        print(name, ":", stock)

for stock in products.values():
    total += stock

print("Total Stock:", total)