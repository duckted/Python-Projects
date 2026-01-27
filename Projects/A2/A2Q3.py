#   Taketoshi Miyamoto
#   10/17/23
#   Mini Calculator

#   Write a program that acts as a mini-calculator.
#   The user will give you two integers followed by an operation (+, -, /, or *).
#   Your program will output the result of performing the operation on the two given integers.


#     Importing the time library
import time

#   Greeting
print("\n\nMini Calc v1.0.0 by: Taketoshi Miyamoto\n")
print("Welcome to the mini calculator machine!\n"
      "This machine will take 2 of your integers as well as an operation.\n"
      "Then, it will calculate following those inputs. Enjoy!\n\n")

#   User input
int1 = int(input('Enter your first number: '))
int2 = int(input("Enter your second number: "))
operation = str(input("Please enter your operation: "))


#     Fake delay...
print("\nCalculating...\n")
time.sleep(0.5)
print("Your answer is: ")


#   Checks which operation, and if the operation is division of 0, then warns user
if 'x' in operation[0]:
      solution = int1 * int2
      print(f"{int1} x {int2} = {solution}")
elif '/' in operation[0]:
      if int1 == 0 or int2 == 0:
            print("You cannot divide with 0. Please try again next time!")
      else:
            solution = int1/int2
            print(f"{int1} / {int2} = {solution}")
elif '+' in operation[0]:
      solution = int1 + int2
      print(f"{int1} + {int2} = {solution}")
elif '-' in operation[0]:
      solution = int1 - int2
      print(f"{int1} - {int2} = {solution}")
else:
      print("Please Enter a valid operation. Please try again next time!")

#     Goodbye message
print("\nThank you for using Mini Calc by Tak! Please come again!")
