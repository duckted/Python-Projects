#   Taketoshi Miyamoto
#   10/24/23
#   Average and sum calculator


print("Welcome to the average and sum calculator!")
numAdd = int(input("How many numbers would you like to add?: "))

if numAdd < 0:
    quit("Invalid Number. Please try again.")

sum = 0
avg = 0

for i in range(numAdd):
    num = int(input(f"Enter integer #{i + 1}: "))
    if num < 0:
        print("Invalid number. Please try again.")
        break
    else:
        sum += num

avg = sum / numAdd

print(f"Your average is: {avg}")
print(f"Your sum is: {sum}")