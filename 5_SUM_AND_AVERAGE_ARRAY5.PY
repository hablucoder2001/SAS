# 1. Ask the user how many numbers they want to enter
n = int(input("Enter the number of elements in the array: "))

if n <= 0:
    print("Invalid number of elements.")
else:
    numbers = []
    
    # 2. Collect the numbers from the user
    print(f"Enter {n} integers:")
    for i in range(n):
        val = int(input(f"Element {i + 1}: "))
        numbers.append(val)
        
    # 3. Calculate sum and average easily using Python's built-in sum()
    total_sum = sum(numbers)
    average = total_sum / n
    
    # 4. Display the results
    print(f"\nSum of elements: {total_sum}")
    print(f"Average of elements: {average:.2f}")