import math

# Get user input for two integers
num1 = int(input("Enter the first integer: "))
num2 = int(input("Enter the second integer: "))

# Calculate and print the max value
max_val = max(abs(num1), abs(num2))
print(f"The maximum value between {num1} and {num2} is: {max_val}")

# Calculate and print the min value
min_val = min(abs(num1), abs(num2))
print(f"The minimum value between {num1} and {num2} is: {min_val}")

# Calculate and print the exponential values
exp1 = abs(num1) ** abs(num2)
exp2 = abs(num2) ** abs(num1)
print(f"{num1} raised to the power {num2} is: {exp1}")
print(f"{num2} raised to the power {num1} is: {exp2}")

# Calculate and print the square roots
sqrt1 = math.sqrt(abs(num1))
sqrt2 = math.sqrt(abs(num2))
print(f"The square root of {num1} is: {sqrt1}")
print(f"The square root of {num2} is: {sqrt2}")
