import requests
import csv

url = "https://randomuser.me/api/?format=csv"

response = requests.get(url)

data = csv.DictReader(response.text.splitlines())

user = next(data)

first_name = user["name.first"]
last_name = user["name.last"]
gender = user["gender"]

if gender == "male":
    print(f"Dl. {first_name} {last_name}")
else:
    print(f"Dna. {first_name} {last_name}")