def greeting(fname, lname, mname = ""):
    print(f"Nice to meet you {fname} {lname}.")
    if mname != "":
        print(f"Your middle name is {mname}.")

greeting("Tak", "Miyamoto")
greeting("Tak", "Miyamoto", "Edwin")