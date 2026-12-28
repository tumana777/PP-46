# class Student:
#
#     def __init__(self, first_name, last_name):
#         self.first_name = first_name
#         self.last_name = last_name
#
#     def __add__(self, other):
#         return "Adding two students"
#
#
#     def __str__(self):
#         return f"{self.first_name} {self.last_name}"
#
# student1 = Student("John", "Doe")
# student2 = Student("Jane", "Smith")
#
# # print(type(student1))
# # print(type(student2))
#
# print(student1 + 5)


# class Vector:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y
#
#     def __add__(self, other):
#         return Vector(self.x + other.x, self.y + other.y)
#
#     def __sub__(self, other):
#         return Vector(self.x - other.x, self.y - other.y)
#
#     def __mul__(self, other):
#         return Vector(self.x * other, self.y * other)
#
#     def __truediv__(self, other):
#         return Vector(self.x / other, self.y / other)
#
#     def __repr__(self):
#         return f"Vector({self.x}, {self.y})"
#
# v1 = Vector(7, 3)
# v2 = Vector(4, 5)

# print(v1)
# print(v2)
#
# print(v1 + v2)

# print(v1 - v2)

# print(v1 * 5)

# print(v1 / 2)

# print(v1 > v2)


# class Multiplier:
#     def __init__(self, x):
#         self.x = x
#
#     def __call__(self):
#         return "I am callable!"
#
# a = Multiplier(5)

# print(callable(a))

# print(a.__call__())

# def test():
#     return "I am a function!"
#
# print(test.__call__())


# class Multiplier:
#     def __init__(self, x):
#         self.x = x
#
#     def __call__(self, y):
#         return self.x * y
#
# a = Multiplier(5)
#
# print(a(7))


# class Test:
#     def __new__(cls):
#         print("Creating a new instance")
#         return super().__new__(cls)
#
#     def __init__(self):
#         print("Initializing the instance")
#
#
# t = Test()

# class Test:
#     def __new__(cls, *args, **kwargs):
#         print("Creating a new instance")
#         return super().__new__(cls)
#
#     def __init__(self, a):
#         self.a = a
#         print("Initializing the instance")
#
#
# t = Test(7)

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.top = None
        self.size = 0

    def empty(self):
        return self.size == 0

    def peek(self):
        if self.empty():
            return "Stack is empty"
        return self.top.data

    def push(self, data):
        new_node = Node(data)

        new_node.next = self.top
        self.top = new_node
        self.size += 1

    def pop(self):

        if self.empty():
            return "Stack is empty"

        popped_element = self.top.data

        self.top = self.top.next
        self.size -= 1
        return popped_element


stack = Stack()
# print(stack.empty())
# print(stack.peek())

stack.push(9)
stack.push(8)
stack.push(12)
stack.push(5)

stack.pop()
stack.pop()
stack.pop()
stack.pop()

print(stack.peek())




