# 1. Get input from the user
user_input = input("Enter a number or string: ")

# 2. Convert to lowercase to make it case-insensitive (just like the C code)
cleaned_input = user_input.lower()

# 3. Check if the string is equal to itself reversed
if cleaned_input == cleaned_input[::-1]:
    print(f"{user_input} is a palindrome.")
else:
    print(f"{user_input} is not a palindrome.")