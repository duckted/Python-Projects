#   Taketoshi Miyamoto
#   10/20/23
#   Lyric guessing game

print("Fill in the blank lyrics!\n(type in the blank lyrics, see if you're as cool as me)\n")

while True:
    print("Never gonna ____ you up")
    guess = input("").lower()
    if guess == 'give':
        print("Good job! You guessed the right lyrics!")
        break
    else:
        print("Nope, try again\n")
