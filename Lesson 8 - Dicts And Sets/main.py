# names = ["oTar", "NiNo", "aLeX", "JoHn", "JaNe", "JeSsIcA"]
#
# name = input("Enter name: ").lower()
#
# for n in names:
#     if n.lower() == name:
#         print(f"Hello {n.capitalize()}")
#         break
# else:
#     print("Name not found")

# my_dict = {}
# empty_dict = dict()
#
# print(my_dict)
# print(type(my_dict))

# names = ["Otar", "Nino", "Alex", "Walter", "John", "Jane", "Jessica", "Megi"]
# ages = [25, 26, 27, 54, 28, 29, 30, 48]
# cities = ["Sofia", "Plovdiv", "Varna", "Burgas", "Sofia", "Plovdiv", "Varna"]
#
# # Otar is 25 years old
#
# for i in range(len(names)):
#     print(f"{names[i]} is {ages[i]} years old and lives in {cities[i]}")


# persons = {
#     "Otar": 25,
#     "Nino": 26,
#     "Alex": 27,
#     "Walter": 54,
#     "John": 28,
#     "Jane": 29,
#     "Jessica": 30,
#     "Megi": 48
# }

# persons = [
#     {
#         "name": "Otar",
#         "age": 25,
#         "city": "Sofia"
#     },
#     {
#         "name": "Nino",
#         "age": 26,
#         "city": "Plovdiv"
#     }
# ]

# mixed_dict = {
#     "name": "This is string",
#     1: "This is integer",
#     None: "This is None",
#     3.14: "This is float",
#     True: "This is boolean",
#     (1, 2, 3): "This is tuple"
# }
#
# # print(len(mixed_dict))
# print(mixed_dict)


# persons = {
#     "Otar": 25,
#     "Nino": 26,
#     "Alex": 27,
#     "Walter": 54,
#     "John": 28,
#     "Jane": 29,
#     "Jessica": 30,
#     "Megi": 48
# }


# print(persons["John"])
# print(persons["Jane"])

# persons["John"] = 30

# del persons["John"]

# persons = {
#     "Otar": 25,
#     "Nino": 26,
#     "Alex": 27,
#     "Walter": 54,
#     "John": 28,
#     "Jane": 29,
#     "Jessica": 30,
#     "Megi": 48
# }

# for name in persons:
#     print(name)

# for name in persons:
#     print(persons[name])

# for name in persons:
#     print(f"{name} is {persons[name]} years old")

# print(persons)

# print(persons.get("tar", "Not found"))
# print(list(persons.keys()))
# print(list(persons.values()))
# print(list(persons.items()))

# for name, age in persons.items():
#     print(f"{name} is {age} years old")

# persons = {
#     "Otar": 25,
#     "Nino": 26,
#     "Alex": 27,
#     "Walter": 54,
#     "John": 28,
#     "Jane": 29,
#     "Jessica": 30,
#     "Megi": 48
# }

# persons.update({"Walter": 49, "Jessy": 30})
# persons.setdefault("Walt", 30)

# popped_name = persons.pop("John")
# popped_name = persons.popitem()
# persons.clear()

# new_names = persons.copy()
#
# print(persons)
# print(new_names)
# print(popped_name)

# names = ["Otar", "Nino", "Alex", "Walter", "John", "Jane", "Jessica", "Megi"]
#
# names_dict = dict.fromkeys(names, "teacher")
#
# print(names_dict)


# my_dict = {i: i ** 2 for i in range(1, 11) if i % 2 == 0}
# my_dict = {i: i ** 2 if i % 2 == 0 else "test" for i in range(1, 11) }

# print(my_dict)


# my_dict = {"name": "otar" for i in range(1, 11)}
#
# print(my_dict)


# students = {
#     "student1": {
#         "name": "otar",
#         "age": 35,
#         "grades": {
#             "math": 5,
#             "english": 4,
#         }
#     },
#     "student2": {
#         "name": "nino",
#         "age": 25,
#         "grades": {
#             "math": 3,
#             "english": 5,
#         }
#     },
#     "student3": {
#         "name": "alex",
#         "age": 25,
#         "grades": {
#             "math": 4,
#             "english": 3,
#         }
#     }
# }
#
# print(students["student1"]["grades"]["english"])
# print(students["student2"]["grades"]["english"])
# print(students["student3"]["grades"]["english"])


# my_set = {7, 5, 4, 2, 9, 4, 6}


# print(type(my_set))
# print(len(my_set))
# print(my_set)

# names_list = ["Otar", "Nino", "Alex", "Jessica", "Otar"]
#
# names_set = set(names_list)

# print(type(names_set))
# print(names_set)

# names = {"Otar", "Nino", "Alex", "Jessica"}
#
# print(names)

# lst = list(names)

# print("Otar" in names)

# names = {"Otar", "Nino", "Alex", "Jessica"}

# names.pop()

# print(names)

# my_set = {7, 100, 5, 4, -200, 2, 9, 4, 6}

# print(my_set)

# print(hash("Otar"))

# names = {"Otar", "Nino", "Alex", "Jessica"}
#
# for name in names:
#     print(name)

# my_set = {1, False, "Otar", 3.14, None, True, (1, 2, 3)}

# print(my_set)
#
# fr_set = frozenset(my_set)
#
# print(fr_set)