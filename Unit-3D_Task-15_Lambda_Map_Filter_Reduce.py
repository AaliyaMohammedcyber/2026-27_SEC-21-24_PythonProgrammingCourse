from functools import reduce

numbers = [1, 2, 3, 4, 5]
square = list(map(lambda x: x ** 2, numbers))
even = list(filter(lambda x: x % 2 == 0, numbers))
sum_all = reduce(lambda x, y: x + y, numbers)

print("Original List:", numbers)
print("Squares:", square)
print("Even Numbers:", even)
print("Sum:", sum_all)