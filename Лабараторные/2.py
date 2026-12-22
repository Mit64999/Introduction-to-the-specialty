count = 0
for i in range(1, 101):
    if i % 2 == 0:
        count = count + 1
print(count)

k = int(input("Введите k: "))
i = 1
while i <= 10:
    print(k, "*", i, "=", k * i)
    i = i + 1