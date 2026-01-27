#   Taketoshi Miyamoto
#   9/27/23
#   Frisbee invoicing software

#   Custom discs for $15 each and standard discs for $8 each with a 10% discount on all orders
#   - Name and address of the online store (make one up)
#   - Name and address of the purchaser
#   - Name and quantity of each item purchased
#   - Price per item
#   - Discount (in dollars)
#   - Subtotal (price before tax)
#   - HST (13%)
#   - Final total

#   Importing the ceil() function to round to 2 decimals
import math

#   Asks for the user's name and address
userName = input("Name: ")
userAddress = input("Address: ")

#   Asks for product amount
numCustom = int(input("\nNumber of custom frisbees: "))
numStandard = int(input("Number of standard frisbees: "))

#   Price for each frisbee
priceCustom = int(numCustom * 15)
priceStandard = int(numStandard * 8)


#   Making the amounts into individual variables to make it easier to see and organize
subtotal = float(priceCustom + priceStandard)
discount = subtotal * 0.1
totalNoHst = subtotal - discount
hst = totalNoHst * 0.13
total = totalNoHst + hst

#   The invoice mail
print("\n\n-------------------------------------------------------------")
print("\n\t\t\t\t\tINVOICE")

#   General information
print("\n  Tak's Frisbees\t\t\tInvoice Date: 9/27/23")
print(f"  1515 Bathurst Street\t\tCustomer Name: {userName}")
print(f"  437-991-0517\t\t\t\tCustomer Address: {userAddress}")
print("\n\n  Product\t\t\tQuantity\t\tPrice")
print(f"\n Custom frisbee\t\t\t{numCustom}\t\t\t{priceCustom}")
print(f" Standard frisbee\t\t{numStandard}\t\t\t{priceStandard}")

#   The math for subtotal, discount, hst, and total
print(f"\n\n\t\t\t\t\t\t\tSubtotal:\t\t\t{math.ceil(subtotal * 100)/100}$")  #   This uses math library's ceil() function to round to
print(f"\t\t\t\t\t\t\tDiscount(%):\t\t{math.ceil(discount * 100)/100}$")     #   2 decimal places
print(f"\t\t\t\t\t\t\tHST(13%)\t\t\t{math.ceil(hst * 100)/100}$")
print(f"\t\t\t\t\t\t\tTotal Due:\t\t\t{math.ceil(total * 100)/100}$")
print("\n-------------------------------------------------------------")