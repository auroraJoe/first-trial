# Even/odd checker
#   Ask the user for a number (use input()).
#   Print whether it’s even or odd.

inp = input("Please enter any number: ")

inp = int(inp)

if inp % 2 == 0:
    print("The number is even.")
else:
    print("The number is odd.")