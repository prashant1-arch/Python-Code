age = int(input("Enter your age: "))

if age >= 18:
    print("You are an adult")

    if age >= 21:
        print("You are above 21")
    else:
        print("You are between 18 and 20")

else:
    print("You are a minor")