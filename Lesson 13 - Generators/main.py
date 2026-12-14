# import faker
# import random
#
# fake = faker.Faker()
#
# def generate_student(n: int):
#     return {
#             "ID": n,
#             "first_name": fake.first_name(),
#             "last_name": fake.last_name(),
#             "age": random.randint(18, 80),
#         }
#
# def generate_students(num: int):
#     # lst = []
#     #
#     # for i in range(1, num + 1):
#     #     lst.append(generate_student(i))
#
#     lst = [generate_student(i) for i in range(1, num + 1)]
#
#     return lst
#
# students = generate_students(100)
#
# print(students)


# def numbers_list():
#     return [i for i in range(1, 1001)]

# def numbers_list():
#     return list(range(1, 1001))

# numbers = numbers_list()
#
# print(numbers)


# def numbers_list():
#     return [1, 2, 3, 4, 5]
#
# numbers = numbers_list()

# for number in numbers:
#     print(number)

# iterator = iter(numbers)
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))

# def generate_numbers():
#     yield 1
#     yield 2
#     yield 3
#     yield 4
#     yield 5
#
# numbers = generate_numbers()

# print(numbers)
# print(next(numbers))
# print(next(numbers))
# print(next(numbers))
# print(next(numbers))
# print(next(numbers))
# print(next(numbers))

# for number in numbers:
#     print(number)

# def generate_numbers():
#     yield 1
#     yield 2
#     yield 3
#     yield 4
#     yield 5
#
#
# numbers = generate_numbers()
#
# for i in range(3):
#     print(next(numbers))


# def numbers_generator(n):
#     for i in range(1, n + 1):
#         yield i
#
# numbers = numbers_generator(50)
#
# for number in numbers:
#     print(number)


# def numbers_list(n):
#     return [i for i in range(1, n + 1)]
#
# def numbers_generator(n):
#     for i in range(1, n + 1):
#         yield i
#
# num_list = numbers_list(50)
# num_gen = numbers_generator(50)
#
# print(num_list)
# print(num_gen)


# def numbers_list(n):
#     return [i for i in range(1, n + 1)]

# def numbers_generator(n):
#     for i in range(1, n + 1):
#         yield i

# num_list = numbers_list(50)
# num_gen = numbers_generator(50)

# for number in num_gen:
#     print(number)
#
# print("=" * 50)
# #
# for num in num_gen:
#     print(num)


# def numbers_generator(n):
#     for i in range(1, n + 1):
#         yield i
#
# num_gen = numbers_generator(50)
#
#
# for i in range(30):
#     print(next(num_gen))
#
# print("=" * 50)
#
# for i in num_gen:
#     print(i)

import time, sys

# def numbers_list(n):
#     return [i for i in range(1, n + 1)]
#
# def numbers_generator(n):
#     for i in range(1, n + 1):
#         yield i


# num_gen = numbers_generator(50_000_000)

# start = time.time()
#
# num_gen = numbers_generator(1_000_000_000)
#
# end = time.time()
#
# print(f"Time: {end - start:.2f} seconds")

# num_gen = numbers_generator(500_000_000)
# num_list = numbers_list(50_000_000)
#
# print(sys.getsizeof(num_gen))
# print(sys.getsizeof(num_list))


# num_list = [num for num in range(1, 1_000_000)]

# generator_expression = (num for num in range(1, 1_000_000))
#
# for num in generator_expression:
#     print(num)


# def first():
#     yield 1
#     yield 2
#
# def second():
#     yield 3
#     yield 4
#
# for i in first():
#     print(i)
#
# def main():
#     yield from first()
#     yield from second()
#
# print(list(main()))

#
# def receiver():
#     value = yield "Ready"
#     yield value
#
# gen = receiver()
# # print(next(gen))
# print(gen.send(None))
# print(gen.send(200))


# def calculator():
#     result = 0
#     while True:
#         number = yield result
#         result += number
#
# calc = calculator()
# print(next(calc))
# print(calc.send(10))
# print(calc.send(20))
# print(calc.send(5))


def counter():
    try:
        number = 0
        while True:
            yield number
            number += 1
    finally:
        print("Generator closed")

gen = counter()
print(next(gen))
print(next(gen))
gen.close()











