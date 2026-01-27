#   Taketoshi Miyamoto
#   10/17/23
#   Emotion Chatbot

#   Write a program that asks the user how they are feeling today (great, good, okay, terrible).
#   Output an appropriate comment for each of these answers.
#   If the user enters a mood other that those listed above, they should be informed that the choice was invalid.
#   Before the program exits, wish the user a great day tomorrow!


#   Greeting
print("\n\nEmotion Chatbot v1.0.0 by: Taketoshi Miyamoto\n")
print("Welcome to the emotion-based chatbot!\n"
      "This machine will ask how you are currently feeling, then it will a comment suitable for your situation.\n"
      "It will also wish you a great day tomorrow! Enjoy!\n\n")

#   User input
feeling = input("How are you feeling? (Great, Good, Okay, Terrible): ").lower()

#   Checks which message to print
if 'g' in feeling[0]:
    if 'r' in feeling[1]:
        print("Nice! I'm also having a great day!")
    elif 'o' in feeling[1]:
        print("I'm doing good too!")
elif 'o' in feeling[0]:
    print("I'm doing ok myself!")
elif 't' in feeling[0]:
    print("I'm sorry to hear that... Is there anything you can do to cheer up?")
else:
    print("Please enter a valid response")

print("\nI hope you have a great day tomorrow!")