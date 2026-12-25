# class Shape:
#     def __init__(self, length, width):
#         self.length = length
#         self.width = width
#
#     def calculate_area(self):
#         return self.length * self.width
#
# class Rectangle(Shape):
#     def calculate_area(self):
#         return f"Rectangle area is {super().calculate_area()}"
#
# class Square(Shape):
#     def __init__(self, side):
#         super().__init__(side, side)
#
#     def calculate_area(self):
#         return f"Square area is {super().calculate_area()}"
#
# class Triangle(Shape):
#     def __init__(self, base, height):
#         super().__init__(base, height)
#
#     def calculate_area(self):
#         return f"Triangle area is {0.5 * super().calculate_area()}"

# rect = Rectangle(10, 5)
#
# print(rect.calculate_area())

# square = Square(10)
#
# print(square.calculate_area())

# triangle = Triangle(7, 10)
#
# print(triangle.calculate_area())



# class Dog:
#     def make_sound(self):
#         print("Woof!")
#
# class Cat:
#     def make_sound(self):
#         print("Meow!")
#
# class Robot:
#     def make_sound(self):
#         print("Beep!")


# class Student:
#     pay = 1000
#     discount = 0.8
#
#     def __init__(self, first_name, last_name, pay, discount):
#         self.first_name = first_name
#         self.last_name = last_name
#         self.pay = pay
#         self.discount = discount
#
#     @classmethod
#     def get_discount(cls):
#         return cls.discount * cls.pay
#
#     @staticmethod
#     def get_rest():
#         weekday = input("Enter the day of the week: ").lower()
#
#         if weekday == "sunday":
#             return "You can rest today!"
#         return "You have to work today!"
#
# student1 = Student("John", "Doe", 900, 0.6)

# print(student1.get_discount())
# print(student1.get_rest())



# class A:
#     def show(self):
#         print("A")
#
# class B(A):
#     def show(self):
#         print("B")
#
# class C(B):
#     def show(self):
#         print("C")

# a = A()
# b = B()
# c = C()

# a.show()
# b.show()
# c.show()

# print(issubclass(B, A))  # True
# print(C.__mro__)
# print(C.__bases__)

# print(C.mro())

# class A:
#     def show(self):
#         print("A")
#
# class B:
#     def show(self):
#         print("B")
#
# class C(A, B):
#     pass
#
# c = C()
#
# # c.show()
# print(C.__mro__)


# class Vehicle:
#     def __init__(self, make, model, year):
#         self.make = make
#         self.model = model
#         self.year = year
#         self.speed = 0
#
#     def accelerate(self, s):
#         self.speed += s
#         return f"The speed is {self.speed}"
#
#     def slow_down(self, s):
#         self.speed -= s
#         return f"The speed is {self.speed}"
#
#     def brake(self):
#         self.speed = 0
#         return f"The speed is {self.speed}"
#
# class ElectricVehicle:
#     def __init__(self, battery_capacity):
#         self.battery_capacity = battery_capacity
#         self.battery_level = 100
#
#     def charge_battery(self, charge_amount):
#         self.battery_level += charge_amount
#
#         if self.battery_level > 100:
#             self.battery_level = 100
#
#         return f"Battery level: {self.battery_level}%"
#
#     def move_electrically(self, amount):
#         self.battery_level -= amount
#
#         if self.battery_level < 0:
#             self.battery_level = 0
#
#         return f"Battery level: {self.battery_level}%"
#
# class ElectricSUV(Vehicle, ElectricVehicle):
#     def __init__(self, make, model, year, battery_capacity):
#         Vehicle.__init__(self, make, model, year)
#         ElectricVehicle.__init__(self, battery_capacity)
#
#     def info(self):
#         return f"This is an electric SUV with a battery capacity of {self.battery_capacity} kWh."
#
# tesla = ElectricSUV("Tesla", "Model Y", 2020, 90)
#
# print(tesla.info())
# print(tesla.move_electrically(50))
# print(tesla.charge_battery(20))



class Student:
    pay = 1000
    discount = 0.8

    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name


    @classmethod
    def get_discount(cls):
        return cls.discount * cls.pay

    @staticmethod
    def get_rest():
        weekday = input("Enter the day of the week: ").lower()

        if weekday == "sunday":
            return "You can rest today!"
        return "You have to work today!"

    # def __repr__(self):
    #     return f"Student(first_name={self.first_name}, last_name={self.last_name})"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"



student1 = Student("John", "Doe")

print(student1)
    
























