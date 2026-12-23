students = {
    "Aisha": {"Maths": 85, "Science": 96, "English": 78},
    "Rahul": {"Maths": 62, "Science": 58, "English": 70},
    "Meena": {"Maths": 95, "Science": 92, "English": 98}
}
topper = ""
highest = 0

for name, subjects in students.items():

    total = sum(subjects.values())

    if total > highest:
        highest = total
        print(total)
        topper = name
        print(name)

print("Class Topper:", topper)
print("Highest Marks:", highest)