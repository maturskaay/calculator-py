from calculator import Calculator

calc = Calculator()

while True:
    print("\nOptions: add, subtract, multiply, divide,quit")
    choice = input("Enter operation: ").lower()

    if choice == "quit":
        print("Exiting Calculator...")
        break

    num1 = float(input("Enter first number:"))
    num2 = float(input("Enter first number:"))

    if choice == "add":
        print("Result:", calc.add(num1, num2))

    elif choice == "subtract":
        print("Result:", calc.subtract(num1, num2))

    elif choice == "multiply":
        print("Result:", calc.multiply(num1, num2))

    elif choice == "divide":
        print("Result:", calc.divide(num1, num2))
    else:
        print("invalid option")