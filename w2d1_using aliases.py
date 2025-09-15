
import numpy as numpibär
import random as rnd
import requests

response = requests.get("https://api.github.com")
print(response.status_code)

print(rnd.randint(1, 10))
print(numpibär.array([1, 2, 6565, 4, 5]))