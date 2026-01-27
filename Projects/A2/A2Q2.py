#   Taketoshi Miyamoto
#   10/17/23
#   Temperature conversion program

#   Write a program that asks the user for the temperature and the unit (‘F’ for Fahrenheit or ‘C’ for Celsius).
#   The program should convert the temperature to the other unit and output the result.
#   Use Google to find the formula for converting the temperature.


#   I will import the time library for this also
import time

#   Greeting
print("\n\nTemp Converter v1.0.0 by: Taketoshi Miyamoto\n")
print("Welcome to the temperature conversion machine!\n\n"
      "This machine will first take your desired temperature in numerical form, \n"
      "then the desired unit. Enjoy!\n\n")

#   User input
temp = int(input("Please enter a temperature in number form: "))
tempUnit = input("Please enter the unit you are using "
                 "(Can be the first letter, or the full word): ").lower()#  Lowered for organization

#   Fake calculation delay...
print("\nCalculating...")
time.sleep(0.5)


#   Checks if the starting letter of the input is either 'f' or 'c' then converts and prints the other unit
if 'c' in tempUnit[0]:
    tempConverted = (temp * 9/5) + 32
    print(f"\nThe temperature in Fahrenheit is {tempConverted} Degrees.\nThank you for using my machine!")
elif 'f' in tempUnit[0]:
    tempConverted = (temp - 32) * 5/9
    print(f"\nThe temperature in Celsius is {tempConverted} Degrees.\nThank you for using my machine!")
else:#  If the user input is neither of these, then it will tell the user.
    print("You must type a valid unit. Please try again next time!")