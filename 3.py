import random

lst = [random.randint(-20, 20) for _ in range(15)]
print("Исходный список:", lst)

sum_negative = 0
for x in lst:
    if x < 0:
        sum_negative += x
print("Сумма отрицательных чисел:", sum_negative)

sum_even = 0
for x in lst:
    if x % 2 == 0:
        sum_even += x
print("Сумма чётных чисел:", sum_even)

sum_odd = 0
for x in lst:
    if x % 2 != 0:
        sum_odd += x
print("Сумма нечётных чисел:", sum_odd)

product_indices_3 = 1
for i in range(0, len(lst), 3):
    product_indices_3 *= lst[i]
print("Произведение элементов с индексами кратными 3:", product_indices_3)

min_idx = lst.index(min(lst))
max_idx = lst.index(max(lst))

start = min(min_idx, max_idx) + 1
end = max(min_idx, max_idx)
product_between_min_max = 1
if start < end:
    for i in range(start, end):
        product_between_min_max *= lst[i]
else:
    product_between_min_max = 0
print("Произведение элементов между min и max:", product_between_min_max)

positive_indices = [i for i, x in enumerate(lst) if x > 0]
if len(positive_indices) >= 2:
    first_pos = positive_indices[0]
    last_pos = positive_indices[-1]
    sum_between_pos = sum(lst[first_pos + 1:last_pos])
else:
    sum_between_pos = 0
print("Сумма элементов между первым и последним положительными:", sum_between_pos)

import random
lst = [random.randint(-20, 20) for _ in range(15)]
print("Исходный список: ",lst)

even_list = []
odd_list = []
negative_list = []
positive_list = []

for x in lst:
    if x % 2 == 0:
        even_list.append(x)
    if x % 2 != 0:
        odd_list.append(x)
    if x < 0:
        negative_list.append(x)
    if x > 0:
        positive_list.append(x)

print("Четные числа: ", even_list)
print("Нечетные числа: ", odd_list)
print("Отрицателные числа: ", negative_list)
print("Положителные числа: ", positive_list)