x = int(input("Введите x: "))
y = int(input("Введи y: "))
print(x ** y)

count = 0
for n in range(100, 1000):
    s = str(n)
    if len(set(s)) < 3:
        count += 1
print(count)

count = 0
for n in range(100, 10000):
    s = str(n)
    if len(set(s)) == len(s):
        count += 1
print(count)

n = input("Введите число: ")
result = ""
for c in n:
    if c != "3" and c != "6":
        result += c
print(result)