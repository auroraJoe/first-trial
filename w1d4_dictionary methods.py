person = {"name": "Rob", "age": 34, "city": "Darmstadt"}

print(person.keys())
print(person.values())
print(person.items())

# loop through dictionary
for key, value in person.items():
    print(f"{key}: {value}")

