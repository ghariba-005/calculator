# project - calculator
def calculator():
# ask user 1 number
    while True:
        try:
            num1 = float(input("Enter first number: "))
            break
        except ValueError:
            print("wrong, you must enter number!")
# ask user for operator
    while True:
        try:
            operator = input("Enter math operator (+,-,* or /): ")
            if operator not in ["+","-","*","/"]:
                raise ValueError("Invalid operator!")
            break
        except ValueError as e:
            print(e)
# ask user for 2 number
    while True:
        try:
            num2= float(input("Enter second number: "))
            break
        except ValueError:
            print("wrong, you must enter number!")
# write function
    if operator == "+":
        print(f"Answer: {num1+num2}")
    elif operator == "-":
        print(f"Answer: {num1-num2}")
    elif operator == "*":
        print(f"Answer: {num1*num2}")
    elif operator == "/":
        if num2 != 0:
            print(f"Answer: {num1/num2}")
        else:
            print("number cannot  be divided by zero")
calculator()