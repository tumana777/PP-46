# class Student:
#     pass
#
# student = Student()
# student1 = Student()
# student2 = Student()
#
# # print(student)
# print(type(student))

# a = int(8)

# class Student:
#     status = True
#     pay = 1000

# print(Student.status)
# print(Student.pay)

# Student.status = False
# Student.pay = 2000

# Student.age = 18
#
# student1 = Student()
# student2 = Student()
#
# print(student1.status)
# print(student1.pay)
#
# print(student2.status)
# print(student2.age)

# class Student:
#     status = True
#     pay = 1000
#
#     def __init__(self):
#         print("This is the init method")
#
# student1 = Student()
# student2 = Student()
# student3 = Student()

# class Student:
#     status = True
#     pay = 1000
#
#     def __init__(self, first_name, last_name, age):
#         self.first_name = first_name
#         self.last_name = last_name
#         self.age = age
#
#     def get_full_name(self):
#         return f"I am {self.first_name} {self.last_name}"
#
# student1 = Student("Walter", "White", 50)
# student2 = Student("Jessie", "Pinkman", 30)
# student3 = Student("John", "Doe", 20)
#
# print(student1.get_full_name())
# print(student2.get_full_name())
# print(student3.get_full_name())


# print(student1.status)
# print(student1.pay)
# print(student1.first_name)
# print(student1.last_name)
# print(student1.age)
#
# print("=" * 100)
#
# print(student2.status)
# print(student2.pay)
# print(student2.first_name)
# print(student2.last_name)
# print(student2.age)



# class Student:
#     status = True
#     pay = 1000
#     total_students = 0
#
#     def __init__(self, first_name, last_name, age):
#         self.first_name = first_name
#         self.last_name = last_name
#         self.age = age
#         # self.status = False
#         Student.total_students += 1
#
#     def get_full_name(self):
#         return f"I am {self.first_name} {self.last_name}"
#
#     def get_email(self, domain="gmail.com"):
#         return f"{self.first_name}.{self.last_name}{self.age}@{domain}".lower()
#
# student1 = Student("Walter", "White", 50)
# student2 = Student("Jessie", "Pinkman", 30)
# student3 = Student("John", "Doe", 20)
#
# print(Student.status)
# print(student1.status)

#
# print(Student.total_students)

# print(student1.get_full_name())
# print(student2.get_full_name())
# print(student3.get_full_name())

# print(student1.get_email())
# print(student2.get_email("yahoo.com"))





