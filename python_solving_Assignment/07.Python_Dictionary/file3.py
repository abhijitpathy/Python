book = {
    "title": "Python Basics",
    "author": "R. Sharma",
    "price": 450
}

print("Title:", book.get("title"))
print("Price:", book.get("price"))
print("Publisher:", book.get("publisher", "Not Available"))