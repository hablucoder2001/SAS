# 1. Read all numbers from input file into a list

with open("input.txt", "r") as fin:

    numbers = [int(x) for x in fin.read().split()]



# 2. Open output file to write results

with open("output.txt", "w") as fout:

    

    # Check for odd count of integers

    if len(numbers) % 2 != 0:

        fout.write("Error: Odd number of integers in input file.\n")

    else:

        # Loop through pairs using step-size of 2

        for i in range(0, len(numbers), 2):

            a, b = numbers[i], numbers[i+1]

            

            # Simple math logic (uses 0 if division by zero happens)

            div = (a // b) if b != 0 else 0

            

            # Write directly to the file

            fout.write(f"Case-{(i//2)+1}: {a+b} {a-b} {a*b} {div}\n")



print("Processing complete. Check output.txt")