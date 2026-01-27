#   Taktoshi Miyamoto
#   10/20/23
#   Rock paper scissors game

score1 = 0
score2 = 0

name1 = input("User 1, Type your name: ")
name2 = input("User 2, Type your name: ")

while True:
    user1 = input(f"{name1}, enter your choice (R, P, S, press Q to quit): ").lower()
    user2 = input(f"{name2}, enter your choice (R, P, S, press Q to quit): ").lower()
    if 'q' in user1 or 'q' in user2:
        if 'q' in user1 and user2:
            print("Program Off")
            break
        else:
            print("Both parties must agree to quit")

    elif 'r' in user1:
        if 'p' in user2:
            score2 += 1
            print(f"{name2} wins!")
            print(f"{name2} has {score2} points!")
        elif 'r' in user2:
            print("A tie! Try again!")
        elif 's' in user2:
            score1 += 1
            print(f"{name1} wins!")
            print(f"{name1} has {score1} points!")
        else:
            print("Invalid option; Please try again")

    elif 'p' in user1:
        if 'p' in user2:
            print("A tie! Try again!")
        elif 'r' in user2:
            score1 += 1
            print(f"{name1} wins!")
            print(f"{name1} has {score1} points!")
        elif 's' in user2:
            score2 += 1
            print(f"{name2} wins!")
            print(f"{name2} has {score2} points!")
        else:
            print("Invalid option; Please try again")

    elif 's' in user1:
        if 'p' in user2:
            score1 += 1
            print(f"{name1} wins!")
            print(f"{name1} has {score1} points!")
        elif 'r' in user2:
            score2 += 1
            print(f"{name2} wins!")
            print(f"{name2} has {score2} points!")
        elif 's' in user2:
            print("A tie! Try again!")
        else:
            print("Invalid option; Please try again")

    else:
        print("Invalid option; Please try again")