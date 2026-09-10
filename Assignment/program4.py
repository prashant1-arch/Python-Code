'''4. List Operations Without Built-in Shortcuts
Given a list of numbers, find the maximum, minimum, sum, average, and second-largest value.
Condition: Do not use max(), min(), sum(), or sort() for the main logic. '''

# Numbers ki list
numbers = [45, 12, 89, 33, 99, 23, 67, 89]

# Initial setup - pehle element se start karenge
max_val = numbers[0]
min_val = numbers[0]
total_sum = 0
count = 0

# Step 1: Maximum, Minimum aur Sum nikalna
for num in numbers:
    total_sum += num
    count += 1
    
    if num > max_val:
        max_val = num
        
    if num < min_val:
        min_val = num

# Average calculation
average = total_sum / count

# Step 2: Second Largest nikalna
# Aisa initial value chunenge jo sabse choti ho
second_max = min_val 

for num in numbers:
    # Maximum se chota ho aur abhi tak ke second_max se bada ho
    if num < max_val and num > second_max:
        second_max = num

# Results
print("Maximum value:", max_val)
print("Minimum value:", min_val)
print("Sum of numbers:", total_sum)
print("Average:", average)
print("Second Largest value:", second_max)