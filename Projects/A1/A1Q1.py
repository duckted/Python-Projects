#   Taketoshi Miyamoto
#   9/27/23
#   BEDMAS Program

#   Write a program that asks the user for four numbers.
#   The program should output the sum of the first two numbers multiplied by the difference of the last two numbers.
#   Be sure to follow BEDMAS.


#   Asks for all 4 numbers
num1 = int(input("Enter your first number\n>>> "))
num2 = int(input("Enter your second number\n>>> "))
num3 = int(input("Enter your third number\n>>> "))
num4 = int(input("Enter your fourth number\n>>> "))

#   The answer to the equation
ans = (num1 + num2) * (num3 - num4)


#   Equation and answer
print()#    Prints an empty line to look good
print("Here is your equation:")#    User-friendly addition
print(f"({num1} + {num2}) x ({num3} - {num4})")
print(f"= {num1 + num2} x {num3 - num4}")
print(f"= {ans}")
print(f"Your answer is: {ans}")
print()
