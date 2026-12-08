
# Simple Calculator Program

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Arithmetic Operations
addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2

print("\n========== CALCULATOR RESULTS ==========")

print(f"First Number  : {num1:g}")
print(f"Second Number : {num2:g}")

print("----------------------------------------")
print(f"Addition       : {addition:g}")
print(f"Subtraction    : {subtraction:g}")
print(f"Multiplication : {multiplication:g}")

if num2 != 0:
    division = num1 / num2
    print(f"Division       : {division:g}")
else:
    print("Division       : Cannot divide by zero")

print("========================================")
