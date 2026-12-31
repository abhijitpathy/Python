#06 Adavnced string loops 
#1 
s = input("enter word")
p = input("enter your choosen character")

n = 0
while p[n:] != "":
    n += 1

repeat = 0
i = 0
while s[i:] != "":
    if s[i:i+n] == p:
        repeat += 1
    i += 1

print(repeat)

#2
s = input("enter word")
digits = "0123456789"
repeat = ""
i = 0

while s[i:] != "":
    ch = s[i]
    c = 0
    while s[i:] != "" and s[i] == ch:
        c += 1
        i += 1
        
    num = ""
    while c > 0:
        num = digits[c % 10] + num
        c //= 10
        
    repeat += ch + num

print(repeat)
#3
s = input("enter word")
i = 0

while s[i:] != "":
    c = 0
    j = 0
    while s[j:] != "":
        if s[j] == s[i]:
            c += 1
        j += 1
    if c == 1:
        print(s[i])
        break
    i += 1
else:
    print(-1)

#4