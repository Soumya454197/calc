def calculator():
    print("Simple Calculator")
    print("Operations: +  -  *  /")

    num1 = input("Enter first number: ")   # ❌ not converted to float
    op = input("Enter operation (+, -, *, /): ")
    num2 = input("Enter second number: ")  # ❌ not converted to float

    if num1 == "" or num2 == "":
        print("Error: Null value entered")  # ❌ program continues anyway

    if op == "+":
        print("Result:", num1 + num2)       # ❌ string concatenation bug
    elif op == "-":
        print("Result:", num1 - num2)       # ❌ TypeError
    elif op == "*":
        print("Result:", num1 * num2)       # ❌ TypeError
    elif op == "/":
        print("Result:", num1 / num2)       # ❌ division without zero check
    else:
        print("Invalid operation")

calculator()
