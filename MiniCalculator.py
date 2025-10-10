while True:
    print()
    print("Python Calculator")
    print("="*20)
    print()

    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))

    operator = input("Enter an operation (+, -, *, /, **, %, sq, r, abs, all): ")
    
    while operator not in ["+","-","*","/","**","all","%", "sq", "r", "abs"]:
        print("Invalid Operator!")
        operator = input("Enter an operation (+, -, *, /, **, %, sq, r, abs, all): ")

    print(f"You chose: {operator}")
    print()

    if operator == "+":
        result = num1 + num2
        print(f"{num1} {operator} {num2} = {result}")

    elif operator == "-":
        result = num1 - num2
        print(f"{num1} {operator} {num2} = {result}")

    elif operator == "*":
        result = num1 * num2
        print(f"{num1} {operator} {num2} = {result}")

    elif operator == "/" and num2 != 0:
        result = num1 / num2
        print(f"{num1} {operator} {num2} = {result}")

    elif operator == "/" and num2 == 0:
        print("Cannot divide by Zero!")

    elif operator == "**":
        result = num1 ** num2
        print(f"{num1} {operator} {num2} = {result}")

    elif operator == "%" and num2 != 0:
        result = num1 % num2
        print(f"{num1} {operator} {num2} = {result}")

    elif operator == "%" and num2 == 0:
        print("Cannot divide by Zero!")

    elif operator == "sq":
        result = num1 ** (1/2)
        print(f"{num1} ^ 1/2 = {result}")

    elif operator == "r" and num2 != 0:
        result = num1 ** (1/num2)
        print(f"{num1} ^ 1/{num2} = {result}")

    elif operator == "r" and num2 == 0:
        print("Cannot divide by Zero!")

    elif operator == "abs":
        r1 = abs(num1)
        r2 = abs(num2)
        print(f"Absolute value of {num1} is: {r1}")
        print(f"Absolute value of {num2} is: {r2}")

    else:
        if num2 != 0:
            print("+:", num1 + num2)
            print("-:", num1 - num2)
            print("*:", num1 * num2)
            print("/:", num1 / num2)
            print("**:", num1 ** num2)
            print("%:", num1 % num2)
            print("sq:", num1 ** (1/2))
            print("r:", num1 ** (1/num2))
            print("abs:", abs(num1), abs(num2))
        else:
            print("+:", num1 + num2)
            print("-:", num1 - num2)
            print("*:", num1 * num2)
            print("/: Cannot divide by 0!")
            print("**:", num1 ** num2)
            print("%: Cannot divide by 0!")
            print("sq:", num1 ** (1/2))
            print("r: Cannot divide by 0!")
            print("abs:", abs(num1), abs(num2))

    
    print()
    reset = input("Press 'C' to calculate again. Press any other key to exit!")
    if reset.lower() != 'c':
        print()
        print("GOODBYE!")
        break
    else:
        continue

