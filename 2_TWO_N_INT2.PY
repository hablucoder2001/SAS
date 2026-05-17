# 1. Get input and split it into a list of words
items = input("Enter expression: ").split()

operator = items[-1]          # Get the last item (the operator)
numbers = items[:-1]          # Get everything else (the numbers)

# 2. Check for an odd number of integers
if len(numbers) % 2 != 0:
    print("Invalid input: odd number of integers.")
else:
    # 3. Pair them up and calculate using a simple loop
    for i in range(0, len(numbers), 2):
        a, b = numbers[i], numbers[i+1]
        
        # Check for division/modulo by zero to prevent crashes
        if b == "0" and operator in ["/", "%"]:
            print("0", end=" ")
        else:
            # Use eval to do the math instantly (e.g., eval("4 + 5"))
            # We use // for division to keep answers as whole numbers like C
            math_op = "//" if operator == "/" else operator
            result = eval(f"{a} {math_op} {b}")
            print(result, end=" ")
            
    print()  # Prints a final new line