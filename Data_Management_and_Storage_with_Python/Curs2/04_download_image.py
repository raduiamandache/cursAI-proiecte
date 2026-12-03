import requests

url = "https://randomuser.me/api/portraits/men/75.jpg"

response = requests.get(url)

with open("user.jpg", "wb") as file:
    file.write(response.content)

print("Image downloaded successfully!")