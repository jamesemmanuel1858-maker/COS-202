print("========== MATHEMATICAL CALCULATOR (MC) ==========")
print("+  Addition")
print("-  Subtraction")
print("*  Multiplication")
print("/  Division")
print("%  Modulus")
print("^  Power")
print("C  Clear")
print("OFF  Exit")

while True:
    operation = input("\nEnter an operation (+, -, *, /, %, ^, C, OFF): ").upper()

    match operation:
        case "C":
            print("Calculator Cleared!")

        case "OFF":
            print("Calculator Closed.")
            break

        case "+" | "-" | "*" | "/" | "%" | "^":
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            match operation:
                case "+":
                    print("Answer =", num1 + num2)
                case "-":
                    print("Answer =", num1 - num2)
                case "*":
                    print("Answer =", num1 * num2)
                case "/":
                    if num2 == 0:
                        print("Division by zero is not allowed!")
                    else:
                        print("Answer =", num1 / num2)
                case "%":
                    print("Answer =", num1 % num2)
                case "^":
                    print("Answer =", num1 ** num2)

        case _:
            print("Invalid operation!")