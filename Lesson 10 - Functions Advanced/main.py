# def adder(a, b):
#     return a + b
#
# result = adder(2, 3)

# def greet(name="Stranger", greeting="Hello"):
#     return f"{greeting} {name}"
#
# print(greet())

# def add(*args):
#     return args

# print(add(5))
# print(add())
# print(add(7, 8))
# print(add(1, 2, 3, 4, 5))
# print(add)

# def add(a, b, *args):
#     print(f"a: {a}, b: {b}, args: {args}")
#
# add(1, 2, 3, 4, 5, 6, 7, 8, 9, 10)

# def sum_of_numbers(*numbers):
#     return sum(numbers)

# print(sum_of_numbers(1, 2, 3, 4, 5, 6, 7, 8, 9, 10))
# print(sum_of_numbers())
# print(sum_of_numbers(2, 7))


# def test(*args, **kwargs):
#     print(args)
#     print(kwargs)
#
# test("Otar", age=25, city="Sofia")


# def test(a, b, *args, **kwargs):
#     print(f"a: {a}, b: {b}")
#     print(args)
#     print(kwargs)
#
# test("Otar", "Tumanishvili", 25, city="Sofia")



# def test():
#     test()
#
# test()


# def factorial(n):
#     if n == 0 or n == 1:
#         return 1
#     return n * factorial(n - 1) # 5 * 4 * 3 * 2 * 1
#
# print(factorial(5))


# def square(n):
#     return n * n


# square = lambda n: n * n
#
# print(square(5))

# text_upper = lambda x: x.upper()
#
# print(text_upper("Hello"))

# add = lambda x, y: x + y
#
# print(add(5, 6))

# def text_capitalize(text):
#     return text.capitalize()
#
#
# names = ["otar", "nino", "alex", "john", "jane", "jessica"]
#
# capitalized_names = map(text_capitalize, names)
#
# print(list(capitalized_names))


# names = ["otar", "nino", "alex", "john", "jane", "jessica"]
#
# capitalized_names = map(lambda x: x.capitalize(), names)
#
# print(list(capitalized_names))


# names = ["otar", "nino", "alex", "john", "jane", "jessica", "ana", "ia", "oto", "gio"]
#
# long_names = filter(lambda x: len(x) > 3, names)
#
# print(list(long_names))

# from functools import reduce
#
# nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#
#
# sum_of_nums = reduce(lambda x, y: x + y, nums)
#
# print(sum_of_nums)


# names = ["otar", "nino", "alex", "john", "jane", "jessica", "ana"]
# ages = [25, 26, 27, 28, 29, 30]
# cities = ["Sofia", "Plovdiv", "Varna", "Burgas", "Sofia", "Plovdiv", "Varna"]
#
# persons = list(zip(names, ages, cities))
#
# print(persons)


# names = ["otar", "nino", "alex", "john", "jane", "jessica", "ana"]
#
#
# sorted_names = sorted(names, reverse=True)
#
# print(sorted_names)



# names = ["otar", "nino", "alex", "john", "jane", "jessica", "ana", "ia", "oto", "gio"]
#
# sorted_names = sorted(names, key=lambda x: len(x), reverse=True)
#
# print(sorted_names)



