# 1. Count how many times the word "wish" can be formed
s = input("Enter a string: ").strip()

counts = {"w": 0, "i": 0, "s": 0, "h": 0}

for i in range(len(s)):
    ch = s[i]
    if ch == "w" or ch == "i" or ch == "s" or ch == "h":
        counts[ch] = counts[ch] + 1

answer = counts["w"]
if counts["i"] < answer:
    answer = counts["i"]
if counts["s"] < answer:
    answer = counts["s"]
if counts["h"] < answer:
    answer = counts["h"]

print(answer)


# 2. Find the total value of a string
s = input("Enter a lowercase string: ").strip()

total = 0
for i in range(len(s)):
    value = ord(s[i]) - ord("a") + 1
    total = total + value

print(total)


# 3. Count substrings with the same first and last character
s = input("Enter a string: ").strip()

counts = {}
for i in range(len(s)):
    ch = s[i]
    counts[ch] = counts.get(ch, 0) + 1

total = 0
for count in counts.values():
    total = total + count * (count + 1) // 2

print(total)


# 4. Count substrings whose length is prime

n = int(input("Enter the string length: "))
s = input("Enter the string: ").strip()

total = 0
for length in range(2, n + 1):
    is_prime = True

    for divisor in range(2, length):
        if length % divisor == 0:
            is_prime = False
            break

    if is_prime:
        total = total + n - length + 1

print(total)


# 5. Find India's rank in the ICPC list
n = int(input("Enter the number of countries: "))

for rank in range(1, n + 1):
    country = input().strip()
    if country == "India":
        print(rank)
        break
