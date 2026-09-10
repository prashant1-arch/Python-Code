'''
1. Student Marks Analyzer
Given a list of student marks, write a Python program to calculate and display:
• Total marks
• Average marks
• Highest marks
• Lowest marks
• Number of students who passed
• Number of students who failed
'''

# Student marks list
marks = [78, 45, 89, 23, 67, 92, 31, 54, 88, 12]

# Variables setup
total = 0
passed = 0
failed = 0

# Highest aur Lowest ki initial values
highest = marks[0]
lowest = marks[0]

# Single loop se sab calculate karna
for mark in marks:
    total += mark
    
    if mark > highest:
        highest = mark
        
    if mark < lowest:
        lowest = mark
        
    if mark >= 40:
        passed += 1
    else:
        failed += 1

average = total / len(marks)

# Print results
print("Total Marks:", total)
print("Average Marks:", average)
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)
print("Passed Students:", passed)
print("Failed Students:", failed)