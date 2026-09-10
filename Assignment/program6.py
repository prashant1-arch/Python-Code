'''Section C — Functions & Data Structures
6. Dictionary-Based Student Record
Create student records using dictionaries with at least the fields Name, Age, and Marks.
Your program should:
• Search for a student
• Update marks
• Find the student with the highest marks
• Calculate average marks '''

# Student records (List of Dictionaries)
students = [
    {"Name": "Prashant", "Age": 20, "Marks": 85},
    {"Name": "kautilya", "Age": 19, "Marks": 92},
    {"Name": "Aman", "Age": 21, "Marks": 78},
    {"Name": "Shaurya", "Age": 20, "Marks": 88}
]

# 1. Search for a student
search_name = "Prashant"
found = False

for student in students:
    if student["Name"].lower() == search_name.lower():
        print("Student Found:", student)
        found = True
        break

if not found:
    print("Student not found!")


# 2. Update marks
update_name = "Aman"
new_marks = 82
updated = False

for student in students:
    if student["Name"].lower() == update_name.lower():
        student["Marks"] = new_marks
        print("Marks updated successfully for", update_name)
        updated = True
        break

if not updated:
    print("Student not found to update marks!")


# 3. Find the student with the highest marks
topper = students[0]

for student in students:
    if student["Marks"] > topper["Marks"]:
        topper = student

print("Topper:", topper["Name"], "with", topper["Marks"], "marks")


# 4. Calculate average marks
total_marks = 0

for student in students:
    total_marks += student["Marks"]

average_marks = total_marks / len(students)
print("Average Marks:", average_marks)