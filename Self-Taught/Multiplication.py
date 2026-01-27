#   Taketoshi Miyamoto
#   10/23/23
#   Multiplication tables


print("Welcome to the multiplication table calculation machine! ")

while True:
    num = int(input("\nTo start, enter an integer between 1 and 12: "))
    if num > 12 or num < 1:
        print("Invalid number. Please try again.")
    else:
        for i in range(12 + 1):
            print(f"{num} x {i} = {num * i}")
        option = input("Process finished. If you would like to quit, \npress Q (if not, press any key): ").lower()
    if option == 'q':
        break
