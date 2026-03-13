# 2.7 Performance Assessment
# Decisions, Loops, Processing, Output Formatting
# Author: Will Hughes
# 3/13/2026
# This program asks the user for their name and ID,
# allows them to guess a predetermined number between 1 and 10, tells
# them if their guess is too low or too high, counts the number of tries,
# and demonstrates both while and for loops that increment the correct number.

# predetermined correct number
correctNumber = 5
# counter variable to track guess attempts
guessCount = 0
# variable to hold user input for each attempt
userGuess = 0

# collect user information
userName = input("Enter your name:")
studentID = input("Enter your student ID:")

print("\nHello ", userName + "!")
print("Student ID: ", studentID)

# guessing loop structure
while userGuess != correctNumber:
    userGuess = int(input("\nPlease guess a number between 1 and 10: "))
    # increment the guessCount variable to track loop iterations
    guessCount += 1

    if userGuess < correctNumber:
        print("You guessed too low")
    elif userGuess > correctNumber:
        print("You guessed too high")
    else: # prints if user enters matching number to correctNumber variable
        print("\nCongratulations, ", userName + " !")
        print("You guessed the number in ", guessCount, " tries!")

# while loop demonstration for five iterations
print("\nOutput from the 'while' loop: ")

# variable to track loop iterations for conditional stop
incrementValue = 1
while incrementValue <= 5: 
    result = correctNumber + incrementValue
    print(correctNumber, " incremented by ", incrementValue, " is ", result)
    incrementValue += 1

# for loop demonstration for five incremental iterations
print("\nOutput from the 'for' loop: ")

for i in range(1, 6):
   result = correctNumber + i
   print(correctNumber, " incremented by ", i, " is ", result)
