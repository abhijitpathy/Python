# 1
t = (4, 7, 9)
print(t)

# 2
colors = ("red", "blue", "green", "yellow")
print(colors[0])
print(colors[-1])

# 3
nums = (12, 5, 8, 20, 3)
print(len(nums))

# 4
fruits = ("apple", "mango", "pear")
fruit = input()
print(fruit in fruits)

# 5
nums = (2, 4, 6, 8, 10, 12)
print(nums[1:4])

# 6
t1 = (1, 3, 5)
t2 = (2, 4)
print(t1 + t2)

# 7
t = ("ha", "ho")
n = int(input())
print(t * n)

# 8
nums = (5, 2, 5, 7, 5, 9)
target = int(input())
print(nums.count(target))

# 9
nums = (14, 3, 9, 6)
print(min(nums))
print(max(nums))
print(sum(nums))

# 10
person = ("Mina", 21, "Pune")
name, age, city = person
print(name)
print(age)
print(city)

# 11
nums = (3, 6, 9, 12, 15)
print(nums[::-1])

# 12
nums = (10, 20, 30, 40, 50)
first, *middle, last = nums
print(first)
print(middle)
print(last)

# 13
nums = (8, 4, 6, 4, 2)
value = int(input())
print(nums.index(value))

# 14
nums = (5, 10, 15, 20)
new_tuple = nums + (25,)
print(new_tuple)

# 15
a = int(input())
b = int(input())
a, b = b, a
print(a)
print(b)