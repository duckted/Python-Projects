def menuOption1():
    print(num1, "+", num2, "=", num1 + num2)
def menuOption2():
    print(num1, "-", num2, "=", num1 - num2)
def menuOption3():
    print(num1, "x", num2, "=", num1 * num2)
def menuOption4():
    print(num1, "/", num2, "=", num1 / num2)
def menuOption5():
    print(num1, "^", num2, "=", num1 ** num2)


while True:
    print("a to add")
    print("s to substract")
    print("m to muliply")
    print("d to divide")
    print("p for exponent")
    option = input("Select one: ").lower()
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    if num1 < 0 or num2 < 0:
        print("Invalid number")
        break
    else:
        if option == 'a':
            menuOption1()
        elif option == 's':
            menuOption2()
        elif option == 'm':
            menuOption3()
        elif option == 'd':
            menuOption4()
        elif option == 'p':
            menuOption5()
        else:
            print("Invalid Option. Try again")