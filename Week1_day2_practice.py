# Write a small Python program that: 
    # Stores your name, age, and a list of 3 favorite foods.
    # Prints them in a nice sentence, e.g.:
    # "My name is Bob, I am 40 years old, and I love pizza, sushi, and tacos."
    # Bonus:
        # Add one more favorite food to the list.
        # Print the last item in the list.

name = "Joshua Treefeller"
age = 3045
favorite = ["mezze", "Marillenknedels", "Hiroshi mushrooms with hot sauce", "salt crackers"]
favorite.remove("salt crackers")


print(f"My name is {name} and I'm gonna be {age} years old in some years. Also I dislike {', '.join(favorite)}.")
favorite.append("hot sauce")
print(favorite[-1])

word = "Python"
print(word[-2])
