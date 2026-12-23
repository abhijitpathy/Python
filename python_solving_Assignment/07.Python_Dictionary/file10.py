price = {
    "Pen": 10,
    "Notebook": 50,
    "Bag": 700,
    "Bottle": 250
}

quantity_sold = {
    "Pen": 120,
    "Notebook": 45,
    "Bag": 8,
    "Bottle": 20
}

total = 0

for product, cost in price.items():

    revenue = cost * quantity_sold.get(product)

    print(product, "Revenue:", revenue)

    total += revenue

print("Total Revenue:", total)