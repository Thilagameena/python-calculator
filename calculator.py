def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Cannot divide by zero!"
    return x / y

print("Addition of 5 and 3 =", add(5, 3))
print("Subtraction of 10 and 7 =", subtract(10, 7))
print("Multiplication of 4 and 2 =", multiply(4, 2))
print("Division of 8 and 2 =", divide(8, 2))
