products = {
    "Pen": 10,
    "Notebook": 50,
    "Bag": 700,
    "Bottle": 250
}

name = input("Enter product name: ").capitalize()

price = products.get(name)

if price == None:
    print("Product not found")
   
else:
     print("Price:", price)
   