import math

def getHyp(side1, side2):
    hypotenuse = math.sqrt(side1 ** 2 + side2 ** 2)
    print(f"The hypotenuse of the right triangle is: {hypotenuse}")

while True:
    # Get user input for sides of the right triangle
    side1 = float(input("Enter the length of the first side: "))
    side2 = float(input("Enter the length of the second side: "))

    # Calculate and print the hypotenuse
    getHyp(side1, side2)

    # Ask the user if they want to continue or quit
    user_choice = input("Do you want to calculate another hypotenuse? (y/n): ").lower()
    if user_choice != 'y':
        break
