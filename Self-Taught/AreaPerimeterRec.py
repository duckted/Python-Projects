#   Taketoshi Miyamoto
#   9/19/2023
#   Calculate Perimeter and Area

length= int(input("Length: "))
width = int(input("Width: "))
perimeter = 2* (length + width)
area = length * width

if length <=0 or width <= 0:
    quit("Some error message")
else:
    print("The Perimeter is:", f"{width} + {width} + {length} + {length} = {perimeter}")
    print("The Area is:", f"{width} x {length} = {area}")