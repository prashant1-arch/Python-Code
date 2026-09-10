
'''7. Functions-Based Calculator
Create separate functions for addition, subtraction, multiplication, and division.
Take the user's choice and numbers as input, call the appropriate function, and display the result.
Expected concepts: Functions, parameters/arguments, return values, and conditional statements. '''

# Functions for basic operations
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed!"
    return a / b

# Menu display
print("--- Simple Calculator ---")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

# User input for choice
choice = input("Enter choice (1, 2, 3, or 4): ")

# Input for two numbers
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Conditional execution based on choice
if choice == '1':
    result = add(num1, num2)
    print("Result:", result)
elif choice == '2':
    result = subtract(num1, num2)
    print("Result:", result)
elif choice == '3':
    result = multiply(num1, num2)
    print("Result:", result)
elif choice == '4':
    result = divide(num1, num2)
    print("Result:", result)
else:
    print("Invalid choice! Please select a valid option.")