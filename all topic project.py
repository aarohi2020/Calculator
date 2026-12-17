# Function for addition
def add(a,b):
    return a + b

# Function for subtraction
def subtract(a,b):
    return a - b

# Function for multiplication
def multiply(a,b):
    return a * b

# Function for division
def divide(a,b):
    if b == 0:
        return "Error: Division by zero"
    return a / b

while True:
    print("Welcome to the simple calculator!")
    print("Select operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    choice = int(input("Enter choice (1/2/3/4/5): "))

    if choice == 5:
        print("Exiting the calculator. Goodbye!")
        break

    elif choice in [1,2,3,4]:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == 1:
            print("Result:", add(num1, num2))
        elif choice == 2:
            print("Result:", subtract(num1, num2))
        elif choice == 3:
            print("Result:", multiply(num1, num2))
        else:
            print("Result:", divide(num1, num2))
else:
    print("Invalid input! Please enter a valid choice.")