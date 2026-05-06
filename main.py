# Calculator

# Creating Functions

# Function for Addition
def addition (number_one, number_two):
    add_numbers = number_one + number_two
    print("The sum of your two number is:", add_numbers)


# Function for Multiplication
def multiplication (number_one, number_two):
    multi_numbers = number_one * number_two
    print("The sum of your two number is:", multi_numbers)


# Function for Substraction
def substract (number_one, number_two):
    minus_numbers = number_one - number_two
    print("The sum of your two number is:", minus_numbers)


# Function for Division
def division (number_one, number_two):
    divide_numbers = number_one / number_two
    print("The sum of your two number is:", divide_numbers)

# Functions Finished    

while True:

    number_one = float(input("Enter Your 1st Number: "))
    number_two = float(input("Enter Your 2nd Number: "))
    operation_done = input("What operation you want to do: ")

    if operation_done == "+":
        addition (number_one, number_two)
    elif operation_done == "*":
        multiplication (number_one, number_two)
    elif operation_done == "/":
        division (number_one, number_two)
    elif operation_done == "-":
        substract (number_one, number_two)
    else:
        print(""""You can only do these operations: "+", "-", "/" and "*" """)

    user_choice = input("Do you want to continue? (y/n): ").lower()
    if user_choice != "y":
        print("You quit.")
        break