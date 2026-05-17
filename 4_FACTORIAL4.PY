import math

# 1. Get input from the user
number = int(input("Enter a positive integer: "))

# 2. Check for negative numbers
if number < 0:
    print("Factorial is not defined for negative numbers.")
else:
    # 3. Use Python's built-in tool to do the math instantly
    result = math.factorial(number)
    
    print(f"Factorial using math module: {result}")
    print(f"✅ Factorial is {result}.")