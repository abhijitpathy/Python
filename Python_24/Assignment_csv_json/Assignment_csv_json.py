import csv
import json
#1
with open("./students.csv","r",encoding="utf-8",newline="")as file:
    reader = csv.reader(file)
    for i in reader:
        print(i)
    
# 2
with open("./products.csv","w",encoding="utf-8",newline="")as file:
    writer = csv.writer(file)
    writer.writerows([["name","price"],["Pen", 10], ["Notebook", 50], ["Pencil", 5]])

# 3


with open("./employee.csv", "a", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([103, "Amit"])

# 4
with open("./student.json","r",encoding="utf-8")as file:
    output = json.load(file)
    print(output["name"])
    print(output["age"])
    print(output["course"])

# 5
profile = {"name": "Ravi", "skills": ["Python", "Git"], "active": True}
with open("./profile.json","w",encoding="utf-8")as file:
    json.dump(profile,file,indent=4,ensure_ascii=False)

# 6 Problem statement: Read the marks from marks.csv and calculate the total and average. Display the average to two decimal places. If there are no student records, print No records found.
with open("./marks.csv","r",encoding="utf-8",newline="")as file:
    total = 0
    count = 0
    reader = csv.DictReader(file)
    for row in reader:
        total+= int(row["marks"])
        count+=1
    if count == 0:
        print("records doest exist")
    else:
        average = total/count
        print(f"average:{average:.2f}")
        print("total:",total)

# 7 Problem statement: Read students.csv and write students with marks greater than or equal to 40 into passed.csv. Include the header even if nobody passes.
with open("./students2.csv",mode="r",encoding="utf-8",newline="")as file1:
    reader = csv.reader(file1)
    with open("./passsed.csv",mode="w",encoding="utf-8",newline ="")as file2:
        writer = csv.writer(file2)
        is_header = True
        for row in reader:
            if is_header:
                writer.writerow(row)
                is_header = False
            elif int(row[1]) >= 40:
                writer.writerow(row)

# 8 Problem statement: Accept a product name and search products.csv without considering letter case. Display its price. Print Product not found if no match exists. Product names are unique.
find_product = input("enter product name:").strip().lower()
found = False
with open("./products.csv","r",encoding="utf-8",newline="")as file:
    reader = csv.reader(file)
    is_header = True
    for row in reader:
        if is_header:
            is_header = False
        elif row[0].lower() == find_product:
            print(f"{row[0]}:{row[1]}")
            found = True
            break
    if not found :
        print("product not found")

# 9 Problem statement: Read the list of student dictionaries in students.json. Display every student tied for the highest marks, in original order. For an empty list, print No students found.
with open("./student2.json","r",encoding="utf-8")as file:
    student = json.load(file)
    if not student:
        print("no student found")
    else:
        max_marks = 0
        for i in student:
            if i["marks"] > max_marks:
                max_marks = i["marks"]
        for i in student:
            if i["marks"] == max_marks:
                print(f"{i["name"]}:{i["marks"]}")

# 10 Problem statement: : Read inventory.json, accept a product ID and new quantity, update the matching product and save the complete list back to the same file. If the ID does not exist, print Product not found and leave the file unchanged. IDs are unique and quantities are non-negative integers.
product_id = int(input("enter id of the product:"))
new_quantity = int(input("enter the quantity:"))
with open("./inventory.json","r",encoding="utf-8")as file:
    inventory = json.load(file)

found = False
for i in inventory:
    if i["id"] == product_id:
        i["quantity"]= new_quantity
        found = True

if found:
    with open("./inventory.json","w",encoding="utf-8")as file:
        json.dump(inventory,file,indent=4,ensure_ascii=False)
else:
    print("product not found")


# 11 Problem statement: Convert every record from students.csv into a dictionary and save the list of dictionaries in students.json. Store marks as integers, not strings. A header-only CSV should produce an empty JSON list.

with open("./student3.csv","r",encoding="utf-8",newline="")as file:
    reader = csv.DictReader(file)
    students = []
    for row in reader:
        students.append({
            "name":row["name"],
            "marks":int(row["marks"])
        })
with open("./students3.json","w",encoding="utf-8")as file:
    json.dump(students,file,indent=4,ensure_ascii= False)

# 12 Problem statement: Read employees.json and create employees.csv with the columns id,name,department in that order. Preserve the order of records and include the header even for an empty JSON list.

with open("./employee.json","r",encoding="utf-8")as file:
    employees = json.load(file)
with open("./employees.csv","w",encoding="utf-8",newline="")as file2:
          writer = csv.writer(file2)
          writer.writerow(["id","name","department"])
          for i in employees:
               writer.writerow([i["id"],i["name"],i["department"]])

# 13 Problem statement: Read product prices from products.json and sales records from sales.csv. Calculate the total quantity sold and total revenue for each product appearing in the sales file. Save the result in sales_report.json, including the overall revenue. All sales contain valid product IDs and positive integer quantities.
with open("./employee2.csv","r",encoding="utf-8")as file:
    reader = csv.DictReader(file)
    summary ={}
    for i in reader:
        department = i["department"]
        salary = int(i["salary"])
        if department not in summary:
            summary[department] = {"count":0,"total_salary":0}
        summary[department]["count"] +=1
        summary[department]["total_salary"] +=1
with open("./summary.json","w",encoding="utf-8")as file:
    json.dump(summary,file,indent=4,ensure_ascii=False)

# 14 Problem statement: Read results.json. Calculate each student's total, average and result. A student passes only if every subject has marks greater than or equal to 40. Write the report to report.csv with averages formatted to two decimal places. Each student has at least one subject.
with open("./results.json", "r", encoding="utf-8") as file:
    students = json.load(file)

with open("./report.csv", "w", encoding="utf-8", newline="") as file2:
    writer = csv.writer(file2)
    writer.writerow(["name", "total", "average", "result"])

    for student in students:
        marks_dict = student["marks"]
        total = 0
        count = 0
        result = "Pass"

        for subject in marks_dict:
            mark = marks_dict[subject]
            total += mark
            count += 1
            if mark < 40:
                result = "Fail"

        average = total / count
        writer.writerow([student["name"], total, f"{average:.2f}", result])

# 15 Problem statement: Read product prices from products.json and sales records from sales.csv. Calculate the total quantity sold and total revenue for each product appearing in the sales file. Save the result in sales_report.json, including the overall revenue. All sales contain valid product IDs and positive integer quantities. 
# Input (products.json):

# {
#     "P101": {"name": "Pen", "price": 10},
#     "P102": {"name": "Notebook", "price": 50}
# }
# Input (sales.csv):

# product_id,quantity
# P101,3
# P102,2
# P101,5
# Expected output (sales_report.json):

# {
#     "products": {
#         "P101": {"name": "Pen", "quantity_sold": 8, "revenue": 80},
#         "P102": {"name": "Notebook", "quantity_sold": 2, "revenue": 100}
#     },
#     "total_revenue": 180
# }


import json
import csv

with open("products.json", "r") as f:
    products = json.load(f)

report = {}
total_revenue = 0

with open("sales.csv", "r") as f:
    reader = csv.DictReader(f)

    for row in reader:
        pid = row["product_id"]
        qty = int(row["quantity"])

        if pid not in report:
            report[pid] = {
                "name": products[pid]["name"],
                "quantity_sold": 0,
                "revenue": 0
            }

        price = products[pid]["price"]

        report[pid]["quantity_sold"] += qty

        revenue = price * qty

        report[pid]["revenue"] += revenue
        total_revenue += revenue

final_report = {
    "products": report,
    "total_revenue": total_revenue
}

with open("sales_report.json", "w") as f:
    json.dump(final_report, f, indent=4)
