# 1
v = [12,7,19,4,25]
print(v[0],v[4])

# 2
colors =["red","blue","green","yellow"]
print(colors[2])

# 3
food =["bread","rice","pasta","soup","salad"]
print(food[-2])
# 4
score = [60 ,75, 80, 90]
score[1]= 85
print(score)

# 5
n = [3, 6 ,9 ,12 ,15 ,18]
print(n[0:3])

# 6
b =["a","b","c","d","e"]
print(b[2:])

# 7
k = [2,4,6,8,10,12,14]
print(k[0::2])

# 8
p = ["p","y","t","h","o"]
print(p[::-1])

# 9
s = [5,10,15]
s.append(20)
print(s)

# 10
m = [1,2,3]
m.extend([4,5])
print(m)

# 11
j = [4,2,4,7,4,9]
j.count(4)
print(j)

# 12
b = [8,3,10,1,6]
b.sort()
print(b)

# 13
k =[
    [11,12,13],
    [21,22,23]
]
print(k[1][0])

# 14
add = 0
j = [[1,2,3,],[4,5,6]]
for i in j[0]:
    add += i
print(add)

# 15
add =[[0,0],[0,0]]
a = [[1,2],[3,4]]
b = [[5,6],[7,8]]
for i in range(2):
    for j in range(2):
         add[i][j] = a[i][j]+b[i][j]
print(add)