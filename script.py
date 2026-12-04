n = int(input("Введите размер стороны квадрата"))
for i in range(n):
    print("*" * n)

h = int(input("ввведите высоту"))
w = int(input("введите ширену"))
for i in range(h):
    print("*" * w)

n = int(input("введите размер стороны квадрата"))
for i in range(n):
    if i == 0 or i == n-1:
        print("*" * n)
    else:
        print("*" + " " * (n - 2) + "*")

h = int(input("введите высоту"))
w = int(input("введите ширену"))
for i in range(h):
    if i == 0 or i == h-1:
        print("*" * w)
    else:
        print("*" + " " * (w - 2) + "*")

def analyze_number():
    num_str = input("Введите число: ")
    digits = [int(d) for d in num_str if d.isdigit()]
    count = len(digits)
    total = sum(digits)
    avg = total / count if count > 0 else 0
    zeros = num_str.count('0')
    print("Количество цифр: {}".format(count))
    print("Сумма цифр: {}".format(total))
    print("Среднее арифметическое: {:.2f}".format(avg))
    print("Количество нулей: {}".format(zeros))

while True:
    print("\nМеню:")
    print("1. Анализировать число")
    print("2. Выход")
    choice = input("Выберите пункт: ")
    if choice == "1":
        analyze_number()
    elif choice == "2":
        break
    else:
        print("Неверный ввод.")

n = int(input("Введите размер клетки: "))
for i in range(n * 2):
    for j in range(n * 2):
        if (i // n + j // n) % 2 == 0:
            print("*", end="")
        else:
            print("_", end="")
    print()

import random

def play_level(questions, max_num):
    score = 0
    for _ in range(questions):
        a = random.randint(2, max_num)
        b = random.randint(2, max_num)
        answer = int(input("{} * {} = ".format(a, b)))
        if answer == a * b:
            score += 1
    return score

print("Выберите уровень сложности:")
print("1. Легкий (5 вопросов, числа до 5)")
print("2. Средний (10 вопросов, числа до 10)")
print("3. Сложный (15 вопросов, числа до 15)")

level = input("Ваш выбор: ")
if level == "1":
    score = play_level(5, 5)
    total = 5
elif level == "2":
    score = play_level(10, 10)
    total = 10
elif level == "3":
    score = play_level(15, 15)
    total = 15
else:
    print("Неверный выбор.")
    exit()

grade = (score / total) * 100
print("\nВаш результат: {} из {} ({:.0f}%)".format(score, total, grade))
if grade >= 90:
    print("Оценка: Отлично!")
elif grade >= 70:
    print("Оценка: Хорошо!")
elif grade >= 50:
    print("Оценка: Удовлетворительно.")
else:
    print("Оценка: Нужно повторить таблицу.")


n = int(input("введите половину высоты ромба"))
for i in range(1, n + 1):
    print(" " * (n - i) + "*" * (2 * i - 1))
for i in range(n - 1, 0, -1):
    print(" " * (n - i) + "*" * (2 * i - 1))