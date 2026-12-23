fruits = {
    "Apple": 120,
    "Banana": 50,
    "Mango": 90
}

name = input("Enter fruit name: ").capitalize()

if name in fruits.keys():
    print("Fruit found")
else:
    print("Fruit not found")

price = int(input("Enter price: "))

if price in fruits.values():
    print("Price found")
else:
    print("Price not found")