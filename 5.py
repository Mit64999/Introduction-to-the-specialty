def print_quote():
    print("\"Don't compare yourself with anyone in this world...")
    print("if you do so, you are insulting yourself.\"")
    print("Bill Gates")

print_quote()

def print_even_between(a, b):
    if a > b:
        a, b = b, a
    for i in range(a, b + 1):
        if i % 2 == 0:
            print(i, end=" ")
    print()

print_even_between(1, 10)
print_even_between(15, 5)

def draw_square(side, char, is_filled):
    if is_filled:
        for _ in range(side):
            print(char * side)
    else:
        for i in range(side):
            if i == 0 or i == side - 1:
                print(char * side)
            else:
                print(char + " " * (side - 2) + char)

draw_square(4, "*", True)
print()
draw_square(4, "#", False)

def product_in_range(a, b):
    if a > b:
        a, b = b, a
    product = 1
    for i in range(a, b + 1):
        product *= i
    return product
print(product_in_range(1, 5))
print(product_in_range(5, 1))

def count_digits(number):
    return len(str(abs(number)))
print(count_digits(3456))
print(count_digits(-123))


def is_palindrome_number(number):
    s = str(number)
    return s == s[::-1]
print(is_palindrome_number(123321))
print(is_palindrome_number(421948))