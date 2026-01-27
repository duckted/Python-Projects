import math

def findMin(x,y,z):
    min_val = min(x,y,z)
    return min_val

while True:
    num1 = int(input("Number 1: "))
    num2 = int(input("Number 2: "))
    num3 = int(input("Number 3: "))
    ansmin = findMin(num1, num2, num3)
    print(f"The smallest number is: {ansmin}")
    quit = input("Quit? y/n: ").lower()
    if quit == "y":
        break
print("Program quit")