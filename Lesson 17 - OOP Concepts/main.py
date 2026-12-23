# class FootballTeam:
#
#     def __init__(self, team_name, coach):
#         self.team_name = team_name
#         self.coach = coach
#         self.players = []
#
#     def add_player(self, player):
#         self.players.append(player)
#
# oto_team = FootballTeam(team_name="Oto", coach="Nino")
#
# print(oto_team)

# oto_team.add_player("Ronaldo")
# oto_team.add_player("Messi")
# oto_team.add_player("Neymar")
#
# print(oto_team.players)

# player1 = {
#     "name": "Ronaldo",
#     "age": 41,
#     "position": "Midfielder",
#     "nationality": "Portugal",
#     "number": 7
# }
#
# print(player1["number"])

# oto_team.add_player(player1)
#
# print(oto_team.players)

# class Person:
#     a = "test"
#
#     def __init__(self, first_name, last_name, age):
#         self.first_name = first_name
#         self.last_name = last_name
#         self.age = age
#
# class Student(Person):
#     pass
#
# class Teacher(Person):
#     pass


# person = Person("Otar", "Tumanishvili", 35)

# print(person.a)

# student = Student("Otar", "Tumanishvili", 35)
#
# print(student.a)


# class SUV:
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
#     def off_road(self):
#         return f"{self.make} {self.model} can drive offroad"
#
#
# class Motorcycle:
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
#     def wheelie(self):
#         return f"{self.make} {self.model} can do a wheelie"
#
# subaru = SUV("Subaru", "Forester", 2020)
# ktm = Motorcycle("KTM", "Duke", 2018)

# print(subaru.speed)
# subaru.accelerate(10)
# subaru.accelerate(25)
# subaru.slow_down(5)
# subaru.brake()
# print(subaru.speed)
# print(subaru.off_road())


# print(ktm.speed)
# ktm.accelerate(10)
# ktm.accelerate(25)
# ktm.slow_down(5)
# # ktm.brake()
# print(ktm.speed)
# print(ktm.wheelie())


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
# class SUV(Vehicle):
#     def off_road(self):
#         return f"{self.make} {self.model} can drive offroad"
#
# class Motorcycle(Vehicle):
#     def wheelie(self):
#         return f"{self.make} {self.model} can do a wheelie"


# subaru = SUV("Subaru", "Forester", 2020)
# ktm = Motorcycle("KTM", "Duke", 2018)
#
# print(subaru.accelerate(10))
# print(subaru.accelerate(25))
# print(subaru.slow_down(5))
# print(subaru.brake())
# print(subaru.off_road())
#
# print(ktm.accelerate(10))
# print(ktm.accelerate(25))
# print(ktm.slow_down(5))
# print(ktm.brake())
# print(ktm.wheelie())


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
# class SUV(Vehicle):
#     def __init__(self, make, model, year, clearance):
#         super().__init__(make, model, year)
#         self.clearance = clearance
#
#     def off_road(self):
#         return f"{self.make} {self.model} can drive offroad"

# class Motorcycle(Vehicle):
#     def wheelie(self):
#         return f"{self.make} {self.model} can do a wheelie"


# subaru = SUV("Subaru", "Forester", 2020, 220)

# print(subaru.make)
# print(subaru.model)
# print(subaru.year)
# print(subaru.speed)
# print(subaru.clearance)
# print(subaru.off_road())

# subaru.accelerate(10)
# subaru.slow_down(5)
# print(subaru.speed)


# class Employee:
#     def __init__(self, name, age, salary):
#         self.name = name # public attribute
#         self._age = age # protected attribute
#         self.__salary = salary # private attribute
#
# employee = Employee("John", 30, 5000)

# employee._age = 35
# print(employee._age)
# print(employee.__salary)
# print(employee._Employee__salary) # Accessing private attribute using name mangling



class Employee:
    def __init__(self, name, age, salary):
        self.name = name # public attribute
        self._age = age # protected attribute
        self.__salary = salary # private attribute

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, value):
        if value < 0:
            raise ValueError("Salary cannot be negative")
        self.__salary = value

    @salary.deleter
    def salary(self):
        del self.__salary

employee = Employee("John", 30, 5000)

print(employee.salary)
employee.salary = 4000
print(employee.salary)














