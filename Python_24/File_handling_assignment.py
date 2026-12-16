# 1
name = "Rahul"

f = open("students.txt", "w")
f.write(name + "\n")
f.close()

# 2
f = open("message.txt", "r")
content = f.read()
print(content, end="")
f.close()

# 3
f = open("subjects.txt", "r")
print(f.readline().rstrip("\n"))
print(f.readline().rstrip("\n"))
f.close()

# 4
f = open("colors.txt", "r")
lines = f.readlines()
print(lines)
f.close()

# 5
new_name = "Amit"

f = open("students1.txt", "a")
f.write(new_name + "\n")
f.close()

# 6
with open("notes.txt", "r") as f:
    lines = f.readlines()

print("Total lines:", len(lines))

# 7
with open("story.txt", "r") as f:
    words = f.read().split()

print("Total words:", len(words))

# 8
marks = []

with open("marks.txt", "r") as f:
    for line in f:
        if line.strip():
            marks.append(int(line.strip()))

if marks:
    total = sum(marks)
    average = total / len(marks)
    print("Total:", total)
    print("Average:", average)
else:
    print("No marks available")

# 9
with open("source.txt", "r") as src, open("destination.txt", "w") as dest:
    dest.write(src.read())

# 10
with open("./data/marks.txt", "r") as f:
    print(f.read(), end="")

# 11
with open("numbers.txt", "r") as infile, \
     open("even.txt", "w") as even_file, \
     open("odd.txt", "w") as odd_file:
    for line in infile:
        if line.strip():
            num = int(line.strip())
            if num % 2 == 0:
                even_file.write(f"{num}\n")
            else:
                odd_file.write(f"{num}\n")

# 12
with open("raw.txt", "r") as infile, open("clean.txt", "w") as outfile:
    for line in infile:
        if line.strip():
            outfile.write(line)

 # 13
search_word = "python"

with open("message1.txt", "r") as f:
    words = f.read().lower().split()

count = words.count(search_word.lower())
print("Occurrences:", count)

# 14
with open("marks1.txt", "r") as infile, open("result.txt", "w") as outfile:
    for line in infile:
        if line.strip():
            name, mark = line.split()
            mark = int(mark)

            if mark >= 40:
                result = "Pass"
            else:
                result = "Fail"

            outfile.write(f"{name} {result}\n")

# 15
new_message = "Day 2: Learned file handling"


with open("diary.txt", "a"):
    pass


with open("diary.txt", "r") as f:
    content = f.read()


with open("diary.txt", "a") as f:
    if content and not content.endswith("\n"):
        f.write("\n")
    f.write(new_message + "\n")



