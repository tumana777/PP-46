# file = open("test.txt", "r")

# data = file.read()

# file.close()

# data = file.read()

# print(data)


# file = open("test.txt", "r")
#
# print(file.readable())
# print(file.writable())
#
# file.close()


# file = open("inner/file.txt", "r")
#
# data = file.read()
#
# file.close()
#
# print(data)

# file = open("../Lesson 13 - Generators/main.py", "r")
#
# data = file.read()
#
# file.close()
#
# print(data)


# file = open("test.txt", "r")
#
# data = file.read()
#
# file.close()
#
# print(type(data))


# file = open("test.txt", "r")
#
# data = file.read()
#
# file.close()
#
# file1 = open("test.txt", "r")
#
# data1 = file1.read()
#
# file1.close()
#
# print(data)
#
# print("=" * 100)
#
# print(data1)

# file = open("test.txt", "r")
#
# data = file.read()
#
# file.seek(8)
#
# data1 = file.read()
#
# file.close()
#
# print(data)
#
# print("=" * 100)
#
# print(data1)


# file = open("test.txt", "r")
#
# data = file.read(15)
# data1 = file.read()
#
# file.close()
#
# print(data)
#
# print("=" * 100)
#
# print(data1)


# file = open("test.txt", "r")
#
# line1 = file.readline()
# line2 = file.readline()
# line3 = file.readline()
# line4 = file.readline()
#
# file.close()
#
# print(line1)
# print(line2)
# print(line3)
# print(line4)

#
# file = open("test.txt", "r")
#
# lines = file.readlines()
#
# file.close()
#
# # print(lines)
#
# new_lines = [line.strip("\n") for line in lines]
#
# # for line in lines:
# #     new_lines.append(line.strip("\n"))
#
# print(new_lines)


# file = open("test.txt", "w")
#
# file.write("Hello World")
#
# file.close()


# file = open("test.txt", "a")
#
# file.write("\nThis is a second line")
#
# file.close()

# file = open("test1.txt", "x")
#
# file.write("Hello World")
#
# file.close()


# file = open("test1.txt", "w+")
#
# print(file.writable())
# print(file.readable())
#
# file.close()


# file = open("test1.txt", "r+")
#
# print(file.writable())
# print(file.readable())
#
# file.close()

# try:
#     file = open("test.txt", "r")
#
#     data = file.read()
#
#     file.close()
#
#     print(data)
# except FileNotFoundError:
#     print("File not found")
#

# with open("test.txt", "r") as file:
#     data = file.read()
#
# print(data)


# names = ["Otar", "Nino", "Alex", "Walter", "John", "Jane", "Jessica", "Megi"]
#
# new_names = [f"{name}\n" for name in names]

# print(new_names)

# with open("test1.txt", "w") as file:
#     file.writelines(new_names)


# name = "Otar"
#
# encoded_name = name.encode("utf-8")
#
# with open("test2.bin", "wb") as file:
#     file.write(encoded_name)

# with open("test2.bin", "rb") as file:
#     data = file.read()
#
# decoded_name = data.decode("utf-8")
#
# print(decoded_name)

# with open("../../images.jpeg", "rb") as file:
#     data = file.read()
#
#     print(data)

    # with open("image.jpeg", "wb") as file1:
    #     file1.write(data)


import csv


# with open("companies.csv", "r") as file:
#     dict_reader = csv.DictReader(file)
#
#     for data in dict_reader:
#         print(data)


# persons = [
#     {"name": "Otar", "age": 25},
#     {"name": "Nino", "age": 26},
#     {"name": "Alex", "age": 27},
#     {"name": "Walter", "age": 28},
# ]
#
# headers = persons[0].keys()
#
# with open("persons.csv", "w") as file:
#     dict_writer = csv.DictWriter(file, fieldnames=headers)
#     dict_writer.writeheader()
#     dict_writer.writerows(persons)





































