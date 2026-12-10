import requests

url_svg = "https://api.dicebear.com/9.x/adventurer/svg?seed=Radu"
url_png = "https://api.dicebear.com/9.x/adventurer/png?seed=Radu"

response_svg = requests.get(url_svg)
response_png = requests.get(url_png)

with open("avatar.svg", "wb") as file:
    file.write(response_svg.content)

with open("avatar.png", "wb") as file:
    file.write(response_png.content)

print("Ambele poze sunt salvate!")