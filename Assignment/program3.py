
'''Section B — Core Python
3. String Analyzer
Take a sentence as input and calculate:
• Total characters
• Total words
• Number of vowels
• Number of consonants
• Number of digits
• Number of spaces'''

# User se sentence input lena
text = input("Enter a sentence: ")

# Counters setup
total_chars = len(text)
total_words = len(text.split())
vowels = 0
consonants = 0
digits = 0
spaces = 0

# Vowels ki list
vowel_list = "aeiouAEIOU"

# Single loop se sab check karna
for char in text:
    if char in vowel_list:
        vowels += 1
    elif char.isalpha():  # Agar letter hai par vowel nahi
        consonants += 1
    elif char.isdigit():  # Agar number/digit hai
        digits += 1
    elif char == " ":     # Agar space hai
        spaces += 1

# Output print karna
print("Total characters:", total_chars)
print("Total words:", total_words)
print("Number of vowels:", vowels)
print("Number of consonants:", consonants)
print("Number of digits:", digits)
print("Number of spaces:", spaces)