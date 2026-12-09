# def snake_case(string):
#     result = ""
#
#     for char in string:
#         if char.isupper():
#             result += "_" + char.lower()
#         else:
#             result += char
#
#     return result.strip("_")
#
#
#
# print(snake_case("firstName"))  # Output: first_name
# print(snake_case("preferredFirstName"))  # Output: preferred_first_name
# print(snake_case("Name"))

# import string
#
# word = "Hello;"
#
# new_word = word.strip(string.punctuation)
#
# print(new_word)

#
# name: str = "Otar"
# age: int = 35
# is_student: bool = False
# pi: float = 3.14
#
# print(pi)


# scores: list = [10, 20, 30, 40, 50]
# scores: list[int] = [10, 20, 30, 40, 50]

# scores: tuple[int, int, int] = (10, 20, 30)

# scores: set[int] = {10, 20, 30, 40, 50}

# set1 = {4, True, "Otar", 3.14, None, (1, 2, 3), 1, False, [1, 2, 3]}

# student: dict[str, int] = {"score": 100, "age": 35}


# def add(a: int, b: int):
#     return a + b
#
# print(add(1, 2))

# def test(a: str, b: str) -> str:
#     return a.upper() + b.lower()
#
# print(test("Hello", "World"))

from typing import Optional, Any

# email: Optional[str] = None

# email: str | None = None

# def get_email(email: str | None = None) -> str:
#     return email.upper()

# data: Any = 123

# def add(a: int, b: int):
#     return a + b
#
# print(add(1, 2))

from faker import Faker

fake = Faker()

print(fake.name())






