import random

# Get user input for the number of coin tosses
num_tosses = int(input("How many times would you like to toss the coin? "))

# Perform coin tosses and print the result
for _ in range(num_tosses):
    # Generate a random number (0 or 1) to represent heads or tails
    toss_result = random.randint(0, 1)

    # Convert the random number to "Heads" or "Tails"
    result_str = "Heads" if toss_result == 0 else "Tails"

    # Print the result of the current toss
    print(result_str)

'''
Pseudo code

Repeat until a valid number of coin tosses is entered:
    Ask the user for the number of times to toss the coin
    Convert the entered value to an integer

For each number in the range of the entered number of coin tosses:
    Generate a random number (0 or 1) to represent heads or tails
    If the random number is 0:
        Set the result string to "Heads"
    Else:
        Set the result string to "Tails"
    
    Display the result string

'''