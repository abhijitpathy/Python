# 1. Create a list of five numbers and print the first and last elements.
numbers = [10, 20, 30, 40, 50]
print(numbers[0])
print(numbers[-1])


# 2. Create a list of five names. Update the second name.
names = ["Amit", "Rahul", "Priya", "Neha", "Rohan"]
names[1] = "Karan"
print(names)


# 3. Traverse a list of numbers using a for loop and print each number.
numbers = [10, 20, 30, 40, 50]
for num in numbers:
    print(num)


# 4. Add an element using append(), insert(), and extend().
numbers = [10, 20, 30]
numbers.append(40)
print(numbers)

numbers.insert(1, 15)
print(numbers)

numbers.extend([50, 60])
print(numbers)


# 5. Remove an element using remove() and pop().
numbers = [10, 20, 30, 40, 50]
numbers.remove(30)
print(numbers)

numbers.pop()
print(numbers)


# 6. Check whether a given value exists in a list using in.
numbers = [10, 20, 30, 40, 50]
if 30 in numbers:
    print("Value exists")
else:
    print("Value does not exist")


# 7. Find the length of a list.
numbers = [10, 20, 30, 40, 50]
print(len(numbers))


# 8. Print the first five elements using slicing.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(numbers[:5])


# 9. Print every second element using slicing.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(numbers[::2])


# 10. Reverse a list using slicing without changing the original list.
numbers = [10, 20, 30, 40, 50]
reversed_list = numbers[::-1]
print(reversed_list)
print(numbers)


# 11. Create a nested list containing three rows of three numbers.
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print(matrix[1][1])


# 12. Traverse a 2D list using nested loops.
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for row in matrix:
    for element in row:
        print(element, end=" ")
    print()


# 13. Create a 2 × 2 matrix and calculate the sum of all elements.
matrix = [
    [1, 2],
    [3, 4]
]

total = 0

for row in matrix:
    for element in row:
        total += element

print("Sum =", total)


# 14. Create two 2 × 2 matrices and add them using nested loops.
matrix1 = [
    [1, 2],
    [3, 4]
]

matrix2 = [
    [5, 6],
    [7, 8]
]

result = [
    [0, 0],
    [0, 0]
]

for i in range(2):
    for j in range(2):
        result[i][j] = matrix1[i][j] + matrix2[i][j]

print("Addition of two matrices:")

for row in result:
    print(row)