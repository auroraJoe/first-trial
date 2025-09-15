# Write a .txt file with 3 lines of your choice, then read and print it.
with open('txtpractice.txt', 'w') as f:
    f.write("This is line 1 with amazing code suggestion.\n")
    f.write("This is line 2.\n")
    f.write("This is line 3.\n")

with open('txtpractice.txt', 'r') as f:
    inhalt = f.read()
    print(inhalt)

    