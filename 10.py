def min_index(lst):
    return lst.index(min(lst))

print(min_index([5, 2, 8, 1, 9]))

def sort_numbers(s):
    nums = list(map(int, s.split()))
    nums.sort()
    return " ".join(map(str, nums))

print(sort_numbers("5 2 8 1 9")) 