start = int(input("Введите начало диапазона: "))
end = int(input("Введите конец диапазона: "))

if start > end:
    start, end = end, start

sum_even = 0
count_even = 0
sum_odd = 0
count_odd = 0
sum_mult9 = 0
count_mult9 = 0

for i in range(start, end + 1):
    if i % 2 == 0:
        sum_even += i
        count_even += 1
    else:
        sum_odd += i
        count_odd += 1
    if i % 9 == 0:
        sum_mult9 += i
        count_mult9 += 1

if count_even > 0:
    avg_even = round(sum_even / count_even, 2)
else:
    avg_even = 0

if count_odd > 0:
    avg_odd = round(sum_odd / count_odd, 2)
else:
    avg_odd = 0

if count_mult9 > 0:
    avg_mult9 = round(sum_mult9 / count_mult9, 2)
else:
    avg_mult9 = 0

print("Сумма чётных:", sum_even)
print("Среднее арифметическое чётных:", avg_even)
print("Сумма нечётных:", sum_odd)
print("Среднее арифметическое нечётных:", avg_odd)
print("Сумма кратных 9:", sum_mult9)
print("Среднее арифметическое кратных 9:", avg_mult9)

length = int(input("Введите длину линии: "))
char = input("Введите символ: ")

for _ in range(length):
    print(char)

while True:
    num = int(input("Введите число (7 для выхода): "))
    if num == 7:
        print("Good bye!")
        break
    if num > 0:
        print("Number is positive")
    elif num < 0:
        print("Number is negative")
    else:
        print("Number is equal to zero")

total = 0
count = 0
maximum = None
minimum = None

while True:
    num = int(input("Введите число (7 для выхода): "))
    if num == 7:
        print("Good bye!")
        break
    total += num
    count += 1
    if maximum is None or num > maximum:
        maximum = num
    if minimum is None or num < minimum:
        minimum = num

print("Сумма:", total)
if maximum is not None:
    print("Максимум:", maximum)
else:
    print("Максимум: нет чисел")

if minimum is not None:
    print("Минимум:", minimum)
else:
    print("Минимум: нет чисел")