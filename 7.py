student = {
    "name": "Анна",
    "age": 18,
    "group": "ИС-11"
}

print(f"Имя: {student['name']}")
print(f"Возраст: {student['age']}")
print(f"Группа: {student['group']}")

product = {
    "name": "Тетрадь",
    "price": 40
}

product["price"] = 55

product["count"] = 3

print(product)

words = {
    "cat": "кот",
    "dog": "собака",
    "book": "книга"
}

print(words.get("book"))

print(words.get("sun", "Перевод не найден"))

backpack = {
    "тетрадь": 3,
    "ручка": 2,
    "яблоко": 1
}

del backpack["яблоко"]
print("яблоко" in backpack)

prices = {
    "хлеб": 50,
    "молоко": 90,
    "сыр": 150
}

for item, price in prices.items():
    print(f"{item} – {price} руб.")