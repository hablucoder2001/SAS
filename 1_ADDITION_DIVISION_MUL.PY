print("Enter expressions (e.g., 8-1= or 9+2=)")

# Get the input from the user
user_input = input("Expression: ").strip()

# 1. Check if it ends with '='
if not user_input.endswith('='):
    print("Error: Missing '=' sign.")
else:
    # 2. Remove the '=' sign so Python can read the math (e.g., "8-1")
    expression = user_input[:-1]
    
    try:
        # 3. Check for division by zero before calculating
        if "/0" in expression or "%0" in expression:
            print("Division by zero error.")
        else:
            # eval() automatically handles +, -, *, /, and %
            result = eval(expression)
            
            # If the result is a whole decimal (like 4.0), turn it into an integer (4)
            if isinstance(result, float) and result.is_integer():
                result = int(result)
                
            print(f"Result: {result}")
            
    except:
        print("Error: Invalid expression.")