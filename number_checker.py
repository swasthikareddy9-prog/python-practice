# Number Checker

number = int(input("Enter a number: "))

# Check whether the number is positive, negative, or zero
if number > 0:
    print("The number is positive.")

elif number < 0:
    print("The number is negative.")

else:
    print("The number is zero.")

# Check whether the number is even or odd
if number % 2 == 0:
    print("The number is even.")
else:
    print("The number is odd.")

# Check whether the number is divisible by 5
if number % 5 == 0:
    print("The number is divisible by 5.")
else:
    print("The number is not divisible by 5.")
