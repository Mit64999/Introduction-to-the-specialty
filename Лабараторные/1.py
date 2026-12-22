n = int(input("Введите число: "))
for i in range(n):
    print(i)

n = int(input("Введите N: "))
total = 0
for i in range(1, n + 1):
    total += i
print("Сумма =", total)

k = int(input("Введите число: "))
for i in range(1, 11):
    print(k, "x", i, "=", k * i)

n = int(input("Введите N: "))
for i in range(2, n + 1, 2):
    print(i)

n = int(input("Введите N: "))
fact = 1
for i in range(1, n + 1):
    fact *= i
print(n, "! =", fact)

n = int(input("Сколько чисел? "))
total = 0
for i in range(n):
    total += int(input("Введите число: "))
print("Среднее =", total / n)


