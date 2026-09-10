'''8. List Comprehension
Using the list below, create new lists using list comprehension for:
• Even numbers
• Squares of the numbers
• Numbers greater than 50
numbers = [10, 25, 40, 55, 70, 85]'''


numbers = [10, 25, 40, 55, 70, 85]

# 1. Even numbers
even_numbers = [num for num in numbers if num % 2 == 0]

# 2. Squares of the numbers
squares = [num ** 2 for num in numbers]

# 3. Numbers greater than 50
above_50 = [num for num in numbers if num > 50]

# Output
print("Original Numbers:", numbers)
print("Even Numbers:", even_numbers)
print("Squares:", squares)
print("Numbers > 50:", above_50)