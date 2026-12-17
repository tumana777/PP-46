def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b

# print(add(5, 3))        # Output: 8

if __name__ == '__main__':
    print("Hello World!")
    print(add(3, 4))