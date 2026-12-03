import requests
import xml.etree.ElementTree as ET

url = "https://randomuser.me/api/?format=XML"

response = requests.get(url)

data = ET.fromstring(response.text)

user = data.find("results")

first_name = user.find("name/first").text
last_name = user.find("name/last").text
gender = user.find("gender").text

if gender == "male":
    print(f"Dl. {first_name} {last_name}")
else:
    print(f"Dna. {first_name} {last_name}")