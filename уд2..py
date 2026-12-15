try:
    num = int(input("Введите целое число: "))
    print(num ** 2)
except ValueError:
    print("Введите целое число")
try:
    a = int(input("Первое число: "))
    b = int(input("Второе число: "))
    print(a / b)
except ValueError:
    print("Нужно ввести два целых числа")
except ZeroDivisionError:
    print("На ноль делить нельзя")
days = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]

try:
    n = int(input("Введите номер дня (1–7): "))
    if n < 1 or n > 7:
        raise IndexError
    print(days[n - 1])
except ValueError:
    print("Введите номер дня")
except IndexError:
    print("Нет такого дня")
finally:
    print("Проверка завершена")