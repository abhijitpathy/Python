employees = {
    "Amit": 35000,
    "Rahul": 45000,
    "Priya": 50000,
    "Neha": 30000,
    "Karan": 60000
}

count = 0

for name, salary in employees.items():
    if salary > 40000:
        print(name, ":", salary)
        count += 1

print("Total employees earning above 40000:", count)