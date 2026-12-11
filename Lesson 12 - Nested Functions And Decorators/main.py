# from faker import Faker
#
# fake = Faker()
#
# def generate_person(num):
#     person = {
#         "id": num,
#         "first_name": fake.first_name(),
#         "last_name": fake.last_name(),
#     }
#
#     return person
#
# persons_list = []
#
# for i in range(1, 11):
#     persons_list.append(generate_person(i))
#
# print(persons_list)

# def outer():
#     # print("I am outer function")
#
#     def inner():
#         return "I am inner function"
#
#     return inner()
#
# print(outer())


# def outer():
#     # print("I am outer function")
#
#     def inner():
#         return "I am inner function"
#
#     return inner
#
# print(outer()())


# def outer(a):
#     def inner(b):
#         return a + b
#
#     return inner(9)
#
#
# print(outer(7))


# def get_multiplier(x):
#
#     def inner(y):
#         return x * y
#
#     return inner
#
# multiplier_by_2 = get_multiplier(2)
# multiplier_by_3 = get_multiplier(3)
#
# print(multiplier_by_2(8))
# print(multiplier_by_2(7))
# print(multiplier_by_2(5))
#
# print(multiplier_by_3(8))
# print(multiplier_by_3(7))
# print(multiplier_by_3(5))


# def main():
#
#     def test():
#         print("Hello from test function")
#
#
#
#     def another_test():
#         print("Hello from another test function")
#
#
#
#     def test_again():
#         print("Hello from test again function")
#
#     test_again()
#     another_test()
#     test()
#
# main()


# x = 10
#
# def outer():
#
#     print(x)
#
# outer()


# x = "Global"
#
# def outer():
#     x = "Enclosing"
#
#     def inner():
#         x = "Local"
#
#         print(x)
#
#     inner()
#
# outer()



# __name__ = "Global"

# def outer():
#     # __name__ = "Enclosing"
#
#     def inner():
#         # __name__ = "Local"
#
#         print(__name__)
#
#     inner()
#
# outer()


# x = 9 # Global
#
# def outer():
#     x = 10 # Enclosing
#
#     def inner():
#         global x
#
#         x = x + 3
#
#         print(x)
#
#     inner()
#
# outer()

# def add(a, b):
#     return a + b
#
# def sub(a, b):
#     return a - b
#
# def multiply(a, b):
#     return a * b
#
# def divide(a, b):
#     return a / b
#
#
# def get_calculator(func, x, y):
#     if callable(func):
#         return func(x, y)
#     return "Not a function"

# print(get_calculator(add, 10, 20))
# print(get_calculator(multiply, 10, 20))
# print(get_calculator(sub, 10, 20))
# print(get_calculator(divide, 10, 20))
# print(get_calculator("add", 10, 20))

# def my_decorator(func):
#     def wrapper():
#         print("Before calling the function")
#         func()
#         print("After calling the function")
#
#     return wrapper
#
# @my_decorator
# def test():
#     print("Hello from test function")
# #
# test()

# def change_value(func):
#     def wrapper(x, y):
#         x += 3
#         y += 3
#         return func(x, y)
#
#     return wrapper
#
# @change_value
# def test(a, b):
#     print(f"a={a}, b={b}")
#
# test(1, 2)

# import time
#
# def time_decorator(func):
#     def wrapper(*args, **kwargs):
#         start_time = time.time()
#         result = func(*args, **kwargs)
#         end_time = time.time()
#         print(f"Time elapsed: {end_time - start_time:.2f} seconds")
#         return result
#     return wrapper
#
# @time_decorator
# def test():
#     input("Press Enter to start the timer...")
#
# @time_decorator
# def test2(a):
#     time.sleep(a)
#
# # test()
# test2(3)

# def repeat(times):
#     def decorator(func):
#         def wrapper():
#             for _ in range(times):
#                 func()
#         return wrapper
#     return decorator
#
# @repeat(3)
# def hello():
#     print("Hello!")
#
# hello()

from functools import wraps

def decorator(func):
    @wraps(func)
    def wrapper():
        return func()
    return wrapper

@decorator
def hello():
    """Hello function documentation"""
    print("Hello")

print(hello.__name__)
print(hello.__doc__)
























