# Function 1 displays the Student ID
def functionOne():
    print("My Student ID is wilhug8130")

# Function 2 takes two numbers, adds them together, then prints and returns the sum
def functionTwo():
    num1 = int(input("Please enter a number: "))
    num2 = int(input("Please enter a number: "))

    total = num1 + num2

    print(f"The sum of {num1} and {num2} is {total}.")

    return total

# Function 3 recieves a value and returns the numeric part of the Student ID
def functionThree(sumValue):
    if sumValue > 5:
        print("The sum is greater than 5")
    else:
        print("The sum is less than 5")

    return 8130

# Main
def main():
    functionOne()  # Calls functionOne to display Student ID
    sumTotal = functionTwo() # Calls functionTwo and assigns returned value to sumTotal variable
    numericID = functionThree(sumTotal) # Calls functionThree and passes sumTotal variable to functionThree then assignes the returned Student ID numbers to numberID variable
    print(f"functionThree returned the value of {numericID}.") # Displays the numericID variable that should be the returned value from functionTwo

# Run program
main()
