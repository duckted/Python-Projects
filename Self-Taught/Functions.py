def my_function():
    print("Hello from a function")
def name_function(fname):
    print(fname, "Smith")
def name_function2(fname, lname):
    print(fname, lname)
def kids_function(*kids):
    print("The youngest child is", kids[2])
def kids_function2(child3, child2, child1):
    print("The youngest child is", child3)
def country_function(country = "Norway"):
    print("I am from", country)
def food_function(food):
    for x in food:
        print(x)

my_function()
name_function("Carlos")
name_function2("Carlos", "Smith")
kids_function("Emil", "Tobias", "Linus")
kids_function2("Emil", child1 = "Linus", child2 = "Tobias")
country_function()
country_function("Japan")
food_function("Curry")