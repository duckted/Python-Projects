#   Taketoshi Miyamoto
#   9/27/23
#   Report card w/ user input

#   Write a program that asks the user for their name,
#   the name of four of their grade 10 subjects, and their final mark for each.
#   The program will print out a report card with all the information in an easy-to-read format.
#   As well, one teacher comment should be included at the end of the report card.


#   Asks the user for their name
name = str(input("What is your name?(Full): "))

#Asks the user for the mark for each course
mark1 = int(input("Final mark for Mathematics: "))
mark2 = int(input("Final mark for English: "))
mark3 = int(input("Final mark for Science: "))
mark4 = int(input("Final mark for Religion: "))


#   The report card
print("\n-----------------------------------------------------------------")
print("\n\t\t\tSt. Michael's College School\n")
print(f"\t\t\tName: {name}\n")
print(f"\t\tSubject Name: Mathematics\tFinal Mark: {mark1}%")
print(f"\t\tSubject Name: English\t\tFinal Mark: {mark2}%")
print(f"\t\tSubject Name: Science\t\tFinal Mark: {mark3}%")
print(f"\t\tSubject Name: Religion\t\tFinal Mark: {mark4}%\n\n")

#   Teacher's Comment w/ if function
if (mark1 + mark2 + mark3 + mark4)/4 >= 85:
    print(f"\tThis year, {name} had an outstanding year in terms \n\tof academic performance. "
          f"\n\tHopefully he can keep this up for the next year!")
elif 61 >=(mark1 + mark2 + mark3 + mark4)/4 <= 84:
    print(f"\tThis year, {name} had an ok year in terms \n\tof academic performance. "
          f"\n\tHopefully he can do better next year!")
else:
    print(f"\tThis year, {name} had a bad year in terms \n\tof academic performance. "
          f"\n\tPlease do better next year!")

print("\n-----------------------------------------------------------------")