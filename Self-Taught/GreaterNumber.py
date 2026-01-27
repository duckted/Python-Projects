#   Taketoshi Miyamoto
#   10/3/23
#   Print the numbers from greatest to least

num1 = int(input("Number 1: "))
num2 = int(input("Number 2:"))
num3 = int(input("Number 3: "))

if num1 != num2 != num3:
    if num1 > num2 and num1 > num3:
        print(f"The greatest number is: {num1}")
    elif num2 > num1 and num2 > num3:
        print(f"The greatest number is {num2}")
    elif num3 > num1 and num3 > num2:
        print(f"The greatest number is {num3}")
