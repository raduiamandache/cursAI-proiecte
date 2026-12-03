#Exercitiu 1

import requests

url = "https://randomuser.me/api/"

response = requests.get(url)
data = response.json()

user = data["results"][0]

first_name = user["name"]["first"]
last_name = user["name"]["last"]
gender = user["gender"]

if gender == "male":
    print(f"Dl. {first_name} {last_name}")
else:
    print(f"Dna. {first_name} {last_name}")