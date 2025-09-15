secret = 7
inp = None

while inp != secret:
    inp = input("Please guess my little secret number: ")
    inp = int(inp)

    if inp > secret:
        print("Ooops, too high! Try it again!")
    elif inp < secret:
        print("Too low! Try again!")
    else:
        print("Yay! You found my secret number!")

