# Задание 1
def show_quote():
    print("\"Don't let the noise of others' opinions")
    print("drown out your own inner voice.\"")
    print("\t\t\t\t\t\t\t\tSteve Jobs")

show_quote()

def odd_between(a, b):
    start, end = min(a, b), max(a, b)
    for i in range(start, end+1):
        if i % 2 != 0:
            print(i, end=" ")
    print()
odd_between(1, 100)


def line(length, direction, symbol):
    if direction == "h":
        print(symbol * length)
    elif direction == "v":
        for i in range(length):
            print(symbol)
line(10, "h", "*")
line(10, "v", "*")

def max1(a, b, c, d):
    return max(a, b, c, d)
print(max1(12, 6, 7, 8))

def sum_range(a, b):
    start, end = min(a, b), max(a, b)
    return sum(range(start, end+1))
print(sum_range(12, 6))

# Задание 6
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

print(is_prime(7))
print(is_prime(10))

# Задание 7
def is_lucky(n):
    s = str(n)
    if len(s) != 6:
        return False
    left = sum(int(d) for d in s[:3])
    right = sum(int(d) for d in s[3:])
    return left == right

print(is_lucky(123420))
print(is_lucky(723422))