# 1
a = {4,2,4,7}
print(a)

# 2
a = {1,3,5,7}
print(5 in a)
# 3
a = {2,4,6}
a.add(8)
print(a)

# 4
a = {10,20,30,40}
a.remove(10)
print(a)

# 5
colors = {"red","blue","red","green","blue"}
print(len(colors))

# 6
a = {1,2,3}
b = {3,4,5}
print(a|b)

# 7
a = {2,4,6,8}
b = {1,2,3,4}
print(a&b)

# 8
a = {1,2,3,4}
b = {3,4,5}
print(a-b)


# 9
a = {1,2,3,4,}
b = {3,4,5,6}
print(a^b)
# 10
a = {5,10,15,20}
a.discard(10)
a.discard(25)
print(a)

# 11
a = {101,102,103,104,105}
b = {103,104,105,106}
print(len(a&b))

# 12
a = {1,2,3,4}
b = {3,4,5,6}
print(a-b)
print(b-a)

# 13
a = {"asha","Ben","Dev"}
b = {"Ben","Cara","Dev","Eli"}
print(len(a|b))

# 14
a = {"python","SQl","Git"}
b = {"python","Git","HTMl"}
print(a-b)
# 15
a = {1,2,3,4,}
b = {2,3,5}
c = {3,4,6}
print(((a & b) | (b & c) | (a & c)) - (a & b & c))