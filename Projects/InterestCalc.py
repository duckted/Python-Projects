#   Taketoshi Miyamoto
#   11/27/23
#   Simple Interest Calculator

#   The function passes 3 parameters and calculates the
#   interest using the formula A = P(1+r)^2
def compoundInterest(P, r, n):

    #   Since r is a percentage, we need to convert it into decimal
    r = r / 100.0

    #   Displays a table chart of the year and the future value
    print("\n☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰")
    print("\n\t\t\t\tYears:\t\tInterest\t\tFuture Value:")
    print("\t\t\t\t━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")

    #   For loop to find the output for each year
    for year in range(1, n + 1):

        #   The formula using P for principal amount, r for interest rate, and n for years
        future_value = P * (1 + r) ** year

        #   Calculate the interest value by subtracting the principal value from the current value
        interest = future_value -P

        #   :.2f is used with format() or f"" to specify  the output 2 decimal points under any circumstances
        print(f"\t\t\t\t{year}\t\t│\t${interest:.2f}\t\t│\t${future_value:.2f}")
        print("\t\t\t\t━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")


#   Intro to program for the user with some ASCII art (these lines are used throughout the whole program)
print("☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰")
print("\n\t\t\t\tInterest Calculator V1.0.0 by Taketoshi Miyamoto")
print("\n\t\t\t\t\tThe program will output the future value\n\t\t\t\t\tin 2 decimal points.")
print("\n☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰\n")

#   The program will loop continuously unless the user wants to exit
while True:

    #   These 3 user inputs will be passed into the function to be calculated
    #   There is an inner while loop for each prompt in order to check if the input is negative
    #   If it is, then it will reprompt the same question, NOT THE WHOLE PROMPT from the beginning

    while True:
        principalP = int(input("\t\t\t\tInput the principal amount: "))

        #   Checks if negative
        if principalP < 0:
            print("\n☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰")
            print("\n\t\t\t\tInvalid input for Principal amount.\n\t\t\t\tPlease try again")
            print("\n☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰\n")
        else:
            break

    while True:
        interestR = int(input("\t\t\t\tInput the interest rate as a percentage: "))

        #   Checks if negative
        if interestR < 0:
            print("\n☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰")
            print("\n\t\t\t\tInvalid input for Interest rate.\n\t\t\t\tPlease try again")
            print("\n☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰\n")
        else:
            break

    while True:
        yearsN = int(input("\t\t\t\tInput the number of years: "))

        #   Checks if negative
        if yearsN < 0:
            print("\n☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰")
            print("\n\t\t\t\tInvalid input for the number of years.\n\t\t\t\tPlease try again")
            print("\n☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰\n")
        else:
            break

    #   Using the function, pass the user input from earlier
    compoundInterest(principalP, interestR, yearsN)

    #   Check if the user wants to exit
    print("\n☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰")
    exit = input("\n\t\t\t\t\t\tWould you like to continue? \n\t\t\t\t\t\t(Press exit to Exit): ").lower()
    print("\n☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰\n")

    #   If the user does want to exit, it breaks from the loop
    if exit == 'exit':
        break

#   Thank you message with ASCII art
print("\t\t\t\t\t\tThank you. See you soon!")
print("\n☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰☰")