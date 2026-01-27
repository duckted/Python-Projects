# Taketoshi Miyamoto
# 10/23/23
# Word printer

# Ask the user for the number of words
while True:
    num_words = int(input("How many words would you like to enter? "))
    if num_words < 0:
        quit("Invalid Number. Please try again")
    if num_words == 0:
        break


# make an empty list to store the words
word_list = []

# Ask the user for words and add them to the list
for i in range(num_words):
    word = input(f"Enter word {i + 1}: ")
    word_list.append(word)

# Print the words with spaces in between
if word_list:
    print("Words entered: " + " ".join(word_list))
else:
    print("No words entered.")


'''
Pseudo Code

Repeat until a valid number of words is entered:
    Ask the user for the number of words
    If the entered number is less than 0:
        Display an error message and quit
    If the entered number is 0:
        Exit the loop

Initialize an empty list called word_list

For each number in the range of the entered number of words:
    Ask the user to enter a word
    Add the entered word to the word_list

If word_list is not empty:
    Display the words entered with spaces in between
Else:
    Display "No words entered."
'''