marks = {
    "Maths": 85,
    "Science": 90,
    "English": 78,
    "Computer": 95,
    "Hindi": 82
}

total = 0

for mark in marks.values():
    total += mark

average = total / len(marks)

print("Total:", total)
print("Average:", average)
print("Highest:", max(marks.values()))
print("Lowest:", min(marks.values()))