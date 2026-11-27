# a = 8

# a = a + 2
# a += 2

# a = a - 2
# a -= 2
#
# a = a * 2
# a *= 2
#
# a = a / 2
# a /= 2
#
# a = a // 2
# a //= 2
#
# a = a % 2
# a %= 2
#
# a = a ** 2
# a **= 2

# print(a)

# print(True and True)
# print(True and False)
# print(False and True)
# print(False and False)
#
# print("=" * 30)
#
# print(True or True)
# print(True or False)
# print(False or True)
# print(False or False)
#
# print("=" * 30)

# print(not (True and True))
# print(not (True and False))
# print(not (False and True))
# print(not (False and False))


# print(False or True or False or True or False)
# print(False and True and False and True and False)
# print(False and True or False and True or False)

# print(0 or 71 or 3.14 or "Hello" or None or True)
# print(0.0 and 71 and 3.14 and "Hello" and None and True)

# print("o" in "Hello")


# a = 8
# b = 2

# print(a > b)
# print(a < b)

# print(a >= b)
# print(a <= b)

# print(a == b)
# print(a != b)

# print(a < b and a != b)
# print(a < b or a != b)

# print("B" > "b")


# a = 4
# b = 4
#
# print(a == b)
# print(a is b)

# print(id(a))
# print(id(b))


# a = int("500")
# b = int("500")
#
# print(id(a))
# print(id(b))

# print(id(a))
# print(id(b))

# print(a == b)
# print(a is b)

# num = int(input("Enter a number: "))
#
# if num > 5:
#     print(f"{num} is greater than 5")
# elif num == 5:
#     print(f"{num} is equal to 5")
# else:
#     print(f"{num} is less than 5")
#
# print("End of the Program")


# name1 = input("Enter your name1: ")
# name2 = input("Enter your name2: ")
#
# if name1 == "nika":
#     print("Hello Nika!")
# if name2 == "otar":
#     print("Hello Otar!")
# elif name2 == "alex":
#     print("Hello Alex!")
# else:
#     print("Hello stranger!")

username = "admin"
password = "123"
phone_number = 123456

user_username = input("Enter your username: ")


if user_username == username:
    user_password = input("Enter your password: ")

    if user_password == password:

        user_phone_number = int(input("Enter your phone number: "))

        if user_phone_number == phone_number:
            print("You are logged in!")
        else:
            print("Wrong phone number!")
    else:
        print("Wrong password!")
else:
    print("Wrong username!")


if True:
    ...
print("Hello")













