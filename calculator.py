#Jashika Shrestha
while True:
    # Get first number
    try:
        num1 = float(input("Enter the first number: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue  # restart the loop

    # Get operator
    operator = input("Enter operator (+, -, *, /): ")

    # Get second number
    try:
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Invalid input. PLease enter a number.")
        continue

    # Perform calculation
    if operator == "+":
        result = num1 + num2
        print(f"{num1} + {num2} = {result}")

    elif operator == "-":
        result = num1 - num2
        print(f"{num1} - {num2} = {result}")

    elif operator == "*":
        result = num1 * num2
        print(f"{num1} * {num2} = {result}")

    elif operator == "/":
        try:
            result = num1 / num2
            print(f"{num1} / {num2} = {result}")
        except ZeroDivisionError:
            print("Error: Cannot divide by zero.")

    else:
        print("Invalid operator!! Please use +, -, *, or /.")

    again = input("Do you want to perform another calculation? (yes/no): ")
    if again.lower() in ["no", "exit"]:
        print("Goodbye! Thanks for using the calculator.")
        break
