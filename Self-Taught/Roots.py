import math

def quadraticFormula(a, b, c):
    # Calculate the discriminant
    discriminant = b**2 - 4*a*c

    # Check if roots are real or complex
    if discriminant >= 0:
        # Real roots
        root1 = (-b + math.sqrt(discriminant)) / (2*a)
        root2 = (-b - math.sqrt(discriminant)) / (2*a)
        return root1, root2
    else:
        # Complex roots
        real_part = -b / (2*a)
        imag_part = math.sqrt(abs(discriminant)) / (2*a)
        root1 = complex(real_part, imag_part)
        root2 = complex(real_part, -imag_part)
        return root1, root2

# Get coefficients from the user
x = int(input("Enter coefficient a: "))
y = int(input("Enter coefficient b: "))
z = int(input("Enter coefficient c: "))

# Calculate and display roots
roots = quadraticFormula(x, y, z)
print("Roots:", roots)
