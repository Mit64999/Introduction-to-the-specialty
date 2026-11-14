try:
    number = int(input("Введите целое число: "))
    print("Квадрат числа:", number ** 2)
except ValueError:
    print("Введите целое число")

try:
    a = int(input("Введите первое число: "))
    b = int(input("Введите второе число: "))
    print("Результат:", a / b)
except ValueError:
    print("Нужно ввести два целых числа")
except ZeroDivisionError:
    print("На ноль делить нельзя")

days = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]

try:
    day_num = int(input("Введите номер дня (1-7): "))

    if day_num < 1 or day_num > 7:
        raise IndexError

    print(days[day_num - 1])

except ValueError:
    print("Введите номер дня")
except IndexError:
    print("Нет такого дня")
finally:
    print("Проверказавершена")