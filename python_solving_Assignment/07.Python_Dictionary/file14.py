# using for loop
contacts = {
    "Amit": "9876543210",
    "Rahul": "9876543211",
    "Priya": "9876543212"
}

for i in range(100):

    print("1. Search Contact")
    print("2. Show All Names")
    print("3. Show All Contacts")
    print("4. Delete All Contacts")
    print("5. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        name = input("Enter name: ")
        print(contacts.get(name, "Contact not found"))

    elif choice == 2:
        for name in contacts.keys():
            print(name)

    elif choice == 3:
        for name, number in contacts.items():
            print(name, ":", number)

    elif choice == 4:
        contacts.clear()
        print("All contacts deleted")

    elif choice == 5:
        print("Exiting...")
        break

    else:
        print("Invalid choice")

# using while loop
contacts = {
    "Amit": "9876543210",
    "Rahul": "9876543211",
    "Priya": "9876543212"
}

while True:

    print("1. Search Contact")
    print("2. Show All Names")
    print("3. Show All Contacts")
    print("4. Delete All Contacts")
    print("5. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        name = input("Enter name: ")
        print(contacts.get(name, "Contact not found"))

    elif choice == 2:
        for name in contacts:
            print(name)

    elif choice == 3:
        for name, number in contacts.items():
            print(name, ":", number)

    elif choice == 4:
        contacts.clear()
        print("All contacts deleted")

    elif choice == 5:
        print("Exiting...")
        break

    else:
        print("Invalid choice")