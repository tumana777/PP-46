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

names = ["Otar", "Nino", "Alex", "Walter", "John", "Jane", "Jessica", "Megi"]

names_dict = dict.fromkeys(names, "teacher")

print(names_dict)










