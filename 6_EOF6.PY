# 1. Demo for Class/Module Not Found
print("Demo: ClassNotFoundException")
try:
    import fake_module  # Try to import something that doesn't exist
except ModuleNotFoundError:
    print("Caught ModuleNotFoundError: Reached an error because this file does not exist.\n")


# 2. Demo for End of File (EOF)
print("Demo: EOFException")
try:
    # Creating an empty file
    open("empty.txt", "w").close() 
    
    # Trying to read a line from a completely empty file
    with open("empty.txt", "r") as f:
        line = f.readlines()[0]  # This crashes instantly because line 0 doesn't exist
except IndexError:
    # In Python, reading past the end of an empty list/file triggers an IndexError
    print("Caught EOF Error: Reached end of file.")