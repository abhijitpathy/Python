students = {
    "Aisha": {"Maths": 85, "Science": 96, "English": 78},
    "Rahul": {"Maths": 62, "Science": 58, "English": 70},
    "Meena": {"Maths": 95, "Science": 92, "English": 98}
}

for name, subjects in students.items():

    total = 0

    print("Student:", name)

    for subject, marks in subjects.items():
        print(subject, ":", marks)
        total += marks

    percentage = total / 3

    print("Total:", total)
    print("Percentage:", percentage, "%")