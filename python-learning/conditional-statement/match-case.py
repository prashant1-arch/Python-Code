choice = int(input("Enter choice (1-3): "))

match choice:
    case 1:
        print("Addition")
    case 2:
        print("Subtraction")
    case 3:
        print("Multiplication")
    case _:
        print("Invalid choice")