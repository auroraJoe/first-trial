phonebook = {
    "Romeo": "3403493409",
    "Juliet": "439023909",
    "Mephisto": "230493409"
}

entered_name = input("Enter a name: ")

try:
    number = phonebook[entered_name]
    print(number)
except KeyError:
    print("wrong name")