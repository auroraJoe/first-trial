# create a dictionary
person = {
    "name": "Hansi",
    "age": 50,
    "hobby": "climbing"
}

# access values
print(person["name"])
print(person["age"])

# add a new key-value pair
person["city"] = "Donaustadt"
print(person)

# update a value
person["age"] = 59

# remove a key
del person ["hobby"]
print(person)