import requests
import yaml

url = "https://randomuser.me/api/?format=yaml"

response = requests.get(url)

data = yaml.safe_load(response.text)

user = data["results"][0]

first_name = user["name"]["first"]
last_name = user["name"]["last"]
gender = user["gender"]

if gender == "male":
    print(f"Dl. {first_name} {last_name}")
else:
    print(f"Dna. {first_name} {last_name}")