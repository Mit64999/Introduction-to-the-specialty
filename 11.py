numbers = [1, 2, 2, 3, 4, 4, 5]
unique = set(numbers)
print(unique)

def intersection(a, b):
    return a & b

set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}
print(intersection(set1, set2))

set1 = {1, 2, 3}
set2 = {3, 4, 5}
result = set1 | set2
print(result)

def difference(a, b):
    return a - b

set1 = {1, 2, 3, 4}
set2 = {3, 4, 5}
print(difference(set1, set2))