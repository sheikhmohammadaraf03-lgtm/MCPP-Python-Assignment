import mymath

while True:
    print("\n===== MY MATH MODULE =====")
    print("1. Factorial")
    print("2. Check Prime Number")
    print("3. Reverse Number")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == '4':
        print("Thank you!")
        break

    elif choice in ['1', '2', '3']:
        num = int(input("Enter a number: "))

        if num < 0 and choice in ['1', '3']:
            print("Please enter a non-negative number.")

        elif choice == '1':
            print("Factorial:", mymath.factorial(num))

        elif choice == '2':
            if mymath.is_prime(num):
                print(num, "is a Prime Number.")
            else:
                print(num, "is not a Prime Number.")

        elif choice == '3':
            print("Reversed Number:", mymath.reverse_number(num))

    else:
        print("Invalid choice! Please try again.")