#Exercitiu 1:

# import requests

# url = "https://api.nationalize.io/"

# response = requests.get(url, params={"name": "Iamandache"})
# data = response.json()

# print(f"Nume: {data['name']}")

# for country in data["country"]:
#     country_id = country["country_id"]
#     probability = country["probability"] * 100

#     print(f"Tara: {country_id}, Probabilitate: {probability:.2f}%")

#Exercitiu 2:

import requests
from datetime import datetime

url = "https://dog.ceo/api/breeds/image/random"

response = requests.get(url)
data = response.json()

photo_url = data["message"]

photo_response = requests.get(photo_url)

file_name = f"catel_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"

with open(file_name, "wb") as photo:
    photo.write(photo_response.content)

print(f"Poza a fost salvata cu succes: {file_name}")