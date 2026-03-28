# Author: Will Hughes
# 1.9PA - Data Types and Basic Math Operators

# Ask the user for their name and student id
name = input("Please enter your name: ")
student_id = input("Please enter your student id: ")

# Ask the user for 2 integers
num1 = int(input("Please enter a whole number: "))
num2 = int(input("Please enter a different whole number: "))

multiplication = num1 * num2
division = num1 / num2
addition = num1 + num2

# Display calculation results formatted to two decimal places
print(f"The result of {num1} times {num2} is: {multiplication:.2f}")
print(f"The result of {num1} divided by {num2} is: {division:.2f}")
print(f"The result of {num1} plus {num2} is: {addition:.2f}")

# Determine which number is larger
if num1 > num2:
    print("Number 1 is larger than Number 2")
elif num1 < num2:
    print("Number 1 is smaller than Number 2")
else:
    print("Both numbers are equal")

print(name)
print(student_id)

# Fix Commit account error
