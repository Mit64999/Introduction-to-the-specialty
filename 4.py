text = input("Введите сроку: ")
cleaned = ""
for char in text:
    if char.isalnum():
        cleaned += char
if cleaned == cleaned[::-1]:
    print("Это палиндромом!")
else:
    print("Это не палиндромом.")

text = input("Введите текст: ")
reserved_input = input("Введите зарезервированные слова (через пробел): ")
reserved_words = reserved_input.split()
words = text.split(" ")

result = []
for word in words:
    clean_word = word.strip(".,!?;:()\"'")
    if clean_word.lower() in [w.lower() for w in reserved_words]:
        new_word = word.replace(clean_word, clean_word.upper())
        result.append(new_word)
    else:
        result.append(word)

new_text = " ".join(result)
print("Изменённый текст:")
print(new_text)

text = input("Введите текст: ")

count = 0
for char in text:
    if char in ".!?":
        count += 1
if text.strip() and text.strip()[-1] not in ".!?":
    count += 1

print("Количество предложений: {}".format(count))