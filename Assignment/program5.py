'''Remove Duplicates & Count Frequency
Use the following list and write a program that creates a list of unique values and calculates the frequency of each
value.
numbers = [10, 20, 10, 30, 20, 40, 10, 50, 30]
Expected concepts: Lists, sets/dictionaries, loops, and counting logic. '''

numbers = [10, 20, 10, 30, 20, 40, 10, 50, 30]

# Unique values ke liye list aur frequency count karne ke liye dictionary
unique_numbers = []
frequency = {}

for num in numbers:
    # Unique values ki list banana
    if num not in unique_numbers:
        unique_numbers.append(num)
    
    # Frequency count karna
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1

# Output print karna
print("Unique values:", unique_numbers)
print("Frequency of each value:")
for key, value in frequency.items():
    print(key, "appears", value, "times")