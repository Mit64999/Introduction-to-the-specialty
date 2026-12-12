fruits = {"apple": 3, "pear": 5}
print(fruits)

data = {"a": 10, "b": 20}

total = 0
for value in data.values():
    total += value
print(total)

fruits = {"apple": 3, "pear": 5}
key = input("Введите ключ: ")

if key in fruits:
    print("есть")
else:
    print("нет")

a1 = {"a": 1, "b": 2}
a2 = {"b": 3, "c": 4}
merged = a1 | a2
print(merged)

scores = {"a": 10, "b": 25, "c": 7}

best_key = None
best_value = None

for key, value in scores.items():
    if best_value is None or value > best_value:
        best_key = key
        best_value = value

print(best_key)  