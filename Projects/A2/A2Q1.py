#   Taketoshi Miyamoto
#   10/17/23
#   Letter Grade Calculator

#   Write a program that asks the user for their class mark (out of a 100).
#   The program should determine the letter grade and output it accordingly.
#   Be sure to consider values which are not valid.


#   I will use the time library to simulate a pause while calculating
import time

#   Greeting
print("\n\nLetter Grade Calc v1.0.0 by: Taketoshi Miyamoto\n")
print("\nHello! Welcome to the letter grade calculator!\n"
      "This calculator will take your grade in percentage\nand convert it into a letter grade")

#   The Input
percentGrade = float(input("\nTo start, please enter your class grade: "))
print("Calculating...\n")
time.sleep(0.5)#  Calculating...

#   Calculation
if 90 <= percentGrade <= 100:
    print("Your letter grade is A+. Nice Job!")
elif 80 <= percentGrade <= 89:
    print("Your letter grade is A. Nice Job!")
elif 70 <= percentGrade <= 79:
    print("Your letter grade is B. You almost had it!")
elif 60 <= percentGrade <= 69:
    print("Your letter grade is C. You almost had it!")
elif 50 <= percentGrade <= 59:
    print("Your letter grade is D. Better luck next time!")
elif percentGrade < 50:
    print("Your letter grade is F. Better luck next time!")
else:
    if percentGrade > 100:
        print("Your grade is invalid. Please enter a valid score.")
    elif percentGrade < 0:
        print("Your grade is invalid. Please enter a valid score.")

