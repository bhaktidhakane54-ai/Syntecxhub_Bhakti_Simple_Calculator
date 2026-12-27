
# Project: Bhakti's Smart Calculator

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero!"
    return a / b


def bhakti_calculator():

    print("================================")
    print("     BHAKTI'S SMART CALCULATOR")
    print("================================")

    while True:

        print("\nChoose Your Operation")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Clear Screen")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "6":
            print("\nThank you for using Bhakti's Calculator!")
            print("Have a nice day!")
            break

        elif choice == "5":
            print("\nCalculator is ready for a new calculation!")
            continue

        elif choice in ["1", "2", "3", "4"]:

            try:
                first = float(input("Enter first number: "))
                second = float(input("Enter second number: "))

                if choice == "1":
                    answer = add(first, second)

                elif choice == "2":
                    answer = subtract(first, second)

                elif choice == "3":
                    answer = multiply(first, second)

                elif choice == "4":
                    answer = divide(first, second)

                print("\n----------------------------")
                print("Your Result is:", answer)
                print("----------------------------")

            except ValueError:
                print("Please enter a valid number!")

        else:
            print("Invalid choice! Select from 1 to 6.")


bhakti_calculator()
