'''2. Number Classification
Write a Python program to examine the numbers from 1 to 100 and identify/count:
• Even numbers
• Odd numbers
• Multiples of 3
• Prime numbers'''

# ?1 even number -->
a = int(input("Enter a number to check if it's even or odd: "))
if a % 2 == 0:
    print(f"{a} is an even number.")
else:
    print(f"{a} is an odd number.")
    
    
# ?2 multiples of 3 -->
b = int(input("Enter a number to check if it's a multiple of 3: "))
if b % 3 == 0:
    print(f"{b} is a multiple of 3.")
else:
    print(f"{b} is not a multiple of 3.")
    
    
#?3 prime number -->
# User se number input lena
num = int(input("Enter a number: "))

if num > 1:
    is_prime = True
    
    # 2 se lekar (num - 1) tak check karenge
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break  # Agar divide ho gaya toh loop wahi rok do
            
    if is_prime:
        print(num, "is a prime number.")
    else:
        print(num, "is not a prime number.")
else:
    print(num, "is not a prime number.")
