
# Day 1: Basic Calculator

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2

print("\n--- Calculator Results ---")
print("Addition:", addition)
print("Subtraction:", subtraction)
print("Multiplication:", multiplication)

if num2 != 0:
    print("Division:", num1 / num2)
else:
    print("Division is not possible by zero.")
