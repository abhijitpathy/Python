# 1
m = (1,2,3,4,5,6)
print(m)

#2
k = ("Abhi",19,"darjeeling")
print(k[0],k[1],k[2])

# 3

h = ("mango","kiwi","lichi","orange","guava")
print(h[0::2])

# 4
h = (1,2,3,4,5,6,7,8,9,10)
print(h[2:7])

# 5
j = (1,2,3,4,5)
print(j[::-1])

# 6
a = (1,2)
b = (3,4)
p = a+b
print(p)

#7
j = ("hii")*3
print(j)

# 8
k = [1,2,50,6,7]
print(50 in k)

#9
l = (1,2,10,2,10,3,10,10)
print(l.count(10))

# 10
g = (1,2,7,34,87,94,-1)
print(max(g),min(g),sum(g))

# 11
k = (1,2,3)
for i in range(1,len(k)+1):
    print(i)

# 12
j = (12,)
print(type(j[0]))

# 13
# j = 1,2,3,4,
# j[0] =3
# print(j) # it shows error because tuple is immutable 

# 14
a = ("abhi",19,98)
x,b,c = a
print(x,b,c)

# 15
a,b = (1,2)
a,b= b,a
print(a,b)
