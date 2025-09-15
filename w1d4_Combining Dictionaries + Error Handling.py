person = {"name": "Susi", "age": 34, "city": "Wien"}

try:
    print (person["foot"])

except KeyError:
    print("The key is not there.")

