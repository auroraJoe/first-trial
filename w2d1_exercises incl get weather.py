import math
import random as rnd
import requests

print(math.sqrt(144))
print(math.sin(math.radians(-90)))

print(rnd.randint(1, 100))

foodlist = ["spaetzle", "würstl", "hoanawasser"]
print(rnd.choice("we are never giving up that shit!"))
print(rnd.choice(foodlist))

getty = requests.get("https://httpbin.org/get")
print(getty.status_code)
print(getty.json())

import requests

# Example: Berlin coordinates (latitude, longitude)
url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 52.52,
    "longitude": 13.41,
    "current_weather": True
}

response = requests.get(url, params=params)

# Check if request succeeded
if response.status_code == 200:
    data = response.json()   # Parse JSON into Python dict
    current = data["current_weather"]
    print("Current temperature:", current["temperature"], "°C")
    print("Wind speed:", current["windspeed"], "km/h")
    print("Wind direction:", current['winddirection'],"°")
else:
    print("Error:", response.status_code)


