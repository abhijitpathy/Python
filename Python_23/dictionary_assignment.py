# 1
name = "Asha"
age = 19

student = {"name": name, "age": age}
print(student)

# 2
data = {'name': 'Ravi', 'city': 'Pune'}
key = 'city'

print(data[key])

# 3
data = {'item': 'pen', 'price': 10}
data['price'] = 15

print(data)

# 4
data = {'name': 'Mina'}
data['course'] = 'Python'

print(data)

# 5
data = {'red': '#f00', 'green': '#0f0', 'blue': '#00f'}
del data['green']

print(data)

# 6
data = {'Math': 90, 'Science': 85, 'English': 88}

for subject, mark in data.items():
    print(subject, mark)

# 7
data = {'name': 'Arun', 'age': 20}
key = 'city'

print(data.get(key, 'Unknown'))

# 8
data = {'book': 120, 'pen': 15, 'bag': 500}

print(sum(data.values()))


# 9
dict1 = {'a': 1, 'b': 2}
dict2 = {'b': 5, 'c': 3}

result = {**dict1, **dict2}
print(result)

# 10
words = "apple pear apple mango pear apple".split()

count = {}

for word in words:
    count[word] = count.get(word, 0) + 1

print(count)


# 11
students = {'Asha': 82, 'Ravi': 95, 'Mina': 88}

name = max(students, key=students.get)

print(name, students[name])



# 12
students = {
    'Asha': {'Math': 90, 'Science': 85},
    'Ravi': {'Math': 78, 'Science': 92}
}

name = 'Ravi'
subject = 'Science'

print(students[name][subject])



# 13
data = {'Asha': 101, 'Ravi': 102, 'Mina': 103}

result = {}

for name, id in data.items():
    result[id] = name

print(result)



# 14
products = {'tea': 40, 'coffee': 80, 'juice': 60, 'water': 20}
minimum = 60

for product in sorted(products):
    if products[product] >= minimum:
        print(product)


# 15
departments = {
    'Sales': ['Asha', 'Ravi'],
    'Tech': ['Mina', 'Ravi']
}

employees = {}

for dept in departments:
    for employee in departments[dept]:
        if employee not in employees:
            employees[employee] = []
        employees[employee].append(dept)

for employee in sorted(employees):
    print(employee + ": " + ", ".join(employees[employee]))
    
