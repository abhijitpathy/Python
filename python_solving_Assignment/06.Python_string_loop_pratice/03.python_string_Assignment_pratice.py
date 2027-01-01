# # 1 Problem Statement: Given an integer N, check whether it contains the consecutive digits 420. Print Caught if it does; otherwise, print Escaped

# n = input("enter your desired integer")
# target = input("enter the integer you want to fing in your desired integer")
# found = False
# for i in range(len(n)):
#     if n[i:i+len(target)] == target:
#         found=True
#         break
# if found:
#     print("caught")
# else:
#     print("not caught")




# 2.
# Problem Statement: Given a compressed string containing lowercase English letters and integers, decompress it by repeating each letter as many times as the integer immediately following it. Consecutive digits represent a single repetition count.
n = input("enter text")

for i in range(0, len(n), 2):
    ch = n[i]
    count = int(n[i + 1])

    for j in range(count):
        print(ch, end="")
print()

# 3
#  Given a string S of even length N, divide it into two equal halves. Check whether both halves are palindromes. A palindrome reads the same forward and backward. Print yes if both halves are palindromes; otherwise, print no.
s = input("enter the string which have pallindrome in each halves")
def palindrome(a):
    n = len(a)
    if n%2 ==0:
        first = a[:n//2]
        second = a[n//2:]
    else:
        first = a[:n//2]
        second = a[n//2+1:]
    return first == first[::-1] and second == second[::-1]

print(palindrome(s))

# 4 Problem Statement: Given a string S, find the length of its longest palindromic substring. A substring is a continuous sequence of characters within a string.
s = input("enter your word :").strip()

max_len = 0

for i in range(len(s)):
    for j in range(i + 1, len(s) + 1):
        word = s[i:j]

       
        if word == word[::-1]:
            max_len = max(max_len, len(word))

print(max_len)

# 5 Problem Statement: Given a sentence S, reverse the order of its words without changing the order or case of the characters within each word.

s = input("enter sentance").strip()
words = s.split()
reversed_words = []

for i in range(len(words) - 1, -1, -1):
    reversed_words.append(words[i])

print(" ".join(reversed_words))
