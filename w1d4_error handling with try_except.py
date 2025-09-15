try:
    number = int(input("Enter a number: "))
    print("Half of it is: ", number / 2)
except ValueError:    # This error occurs if the input cannot be converted to an integer (e.g., letters or symbols)
    print("That's not a valid number!")

