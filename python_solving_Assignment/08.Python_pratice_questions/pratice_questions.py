# 1. Count letters
text = input()
letters = sum(1 for ch in text if ch.isalpha())
print(f"Letters = {letters}")

# 2. Count digits and spaces
text = input()
digits = sum(1 for ch in text if ch.isdigit())
spaces = text.count(" ")
print(f"Digits = {digits}")
print(f"Spaces = {spaces}")

# 3. Find a letter
text = input()
target = input().strip().lower()
count = text.lower().count(target)
print(f"Count = {count}")

# 4. Count vowels and consonants
text = input()
vowels = 0
consonants = 0

for ch in text.lower():
    if ch.isalpha():
        if ch in "aeiou":
            vowels += 1
        else:
            consonants += 1

print(f"Vowels = {vowels}, Consonants = {consonants}")


print(f"Consonants = {count}")

# 6. Check the case of letters
code = input()
upper = 0
lower = 0

for ch in code:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1

print(f"Uppercase = {upper}")
print(f"Lowercase = {lower}")


# 7. Analyse a signboard
msg = input()
vowels = 0
consonants = 0

for ch in msg.lower():
    if ch.isalpha():
        if ch in "aeiou":
            vowels += 1
        else:
            consonants += 1

print(f"Vowels = {vowels}")
print(f"Consonants = {consonants}")


# 8. Inspect a username
username = input()
upper = 0
lower = 0

for ch in username:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1

print(f"Uppercase = {upper}")
print(f"Lowercase = {lower}")




# 9. Add daily sales
sales = list(map(int, input().split()))
print(f"Total = {sum(sales)}")

# 10. Count even and odd numbers
nums = list(map(int, input().split()))
even = sum(1 for n in nums if n % 2 == 0)
odd = len(nums) - even
print(f"Even = {even}")
print(f"Odd = {odd}")

# 11. Count a chosen value
nums = list(map(int, input().split()))
target = int(input())
print(f"Count = {nums.count(target)}")

# 12. Find the temperature range
temps = list(map(int, input().split()))
high, low = max(temps), min(temps)
print(f"Highest = {high}")
print(f"Lowest = {low}")
print(f"Difference = {high - low}")

# 13. Busiest day
visitors = list(map(int, input().split()))
most = max(visitors)
print(f"Most visitors = {most}")
print(f"Days = {visitors.count(most)}")

# 14. Cheapest ticket
prices = list(map(int, input().split()))
lowest = min(prices)
print(f"Lowest price = {lowest}")
print(f"Tickets = {prices.count(lowest)}")

# 15. Best jump
jumps = list(map(int, input().split()))
longest = max(jumps)
print(f"Longest jump = {longest}")
print(f"Count = {jumps.count(longest)}")

# 16. Fastest lap
laps = list(map(int, input().split()))
fastest = min(laps)
print(f"Fastest time = {fastest}")
print(f"Count = {laps.count(fastest)}")


# 17. Remove repeated numbers
nums = set(map(int, input().split()))
print(*sorted(nums))

# 18. Count different cities
cities = set(input().split())
print(f"Cities = {len(cities)}")

# 19. Check a seat number
booked = set(map(int, input().split()))
seat = int(input())
print("Booked" if seat in booked else "Available")

# 20. Count repeated scans
scans = input().split()
unique_scans = set(scans)
print(f"Repeat scans = {len(scans) - len(unique_scans)}")

# 21. Find common hobbies
person1 = set(input().split())
person2 = set(input().split())
print(f"Shared hobbies = {len(person1 & person2)}")

# 22. Combine two guest lists
list1 = set(input().split())
list2 = set(input().split())
print(f"Guests = {len(list1 | list2)}")

# 23. Count library visitors
cards = set(input().split())
print(f"Readers = {len(cards)}")

# 24. Check a parcel
ready = set(input().split())
parcel = input().strip()
print("Ready" if parcel in ready else "Pending")




# 25. Look up a mark
names = input().split()
marks = map(int, input().split())
student_marks = dict(zip(names, marks))
query = input().strip()
print(student_marks.get(query, "Not found"))

# 26. Check a product
products = input().split()
prices = map(int, input().split())
catalog = dict(zip(products, prices))
query = input().strip()
print(catalog.get(query, "Not found"))

# 27. Update stock
products = input().split()
quantities = map(int, input().split())
stock = dict(zip(products, quantities))
item, added = input().split()
stock[item] += int(added)
print(f"{item} = {stock[item]}")

# 28. Find the top scorer
names = input().split()
scores = map(int, input().split())
results = dict(zip(names, scores))
top_student = max(results, key=results.get)
print(f"Name = {top_student}")
print(f"Score = {results[top_student]}")

# 29. Count word frequencies
words = input().split()
counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1
for word, count in counts.items():
    print(f"{word} = {count}")

# 30. Count votes
votes = input().split()
tally = {}
for candidate in votes:
    tally[candidate] = tally.get(candidate, 0) + 1
query = input().strip()
print(f"Votes = {tally.get(query, 0)}")




# 31. Read the ends
nums = tuple(map(int, input().split()))
print(f"First = {nums[0]}")
print(f"Last = {nums[-1]}")

# 32. Unpack a date
date_tuple = tuple(map(int, input().split()))
day, month, year = date_tuple
print(f"Day = {day}")
print(f"Month = {month}")
print(f"Year = {year}")

# 33. Slice a tuple
nums = tuple(map(int, input().split()))
print(nums[:3])

# 34. Count a size
sizes = tuple(map(int, input().split()))
requested = int(input())
print(f"Pairs = {sizes.count(requested)}")

# 35. Find the first position
nums = tuple(map(int, input().split()))
target = int(input())
idx = nums.index(target) if target in nums else -1
print(f"Index = {idx}")

# 36. Check delivery times
times = tuple(map(int, input().split()))
shortest = min(times)
print(f"Shortest time = {shortest}")
print(f"Deliveries = {times.count(shortest)}")
