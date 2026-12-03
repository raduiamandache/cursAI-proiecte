import requests

term = input("Enter a search term: ")

url = "https://icanhazdadjoke.com/search"

headers = {"Accept": "application/json"}
params = {"term": term}

response = requests.get(url, headers=headers, params=params)
response.raise_for_status()

data = response.json()

if data["results"]:
    joke = data["results"][0]

    joke_id = joke["id"]

    print(joke["joke"])

    image_url = f"https://icanhazdadjoke.com/j/{joke_id}.png"

    image = requests.get(image_url)
    image.raise_for_status()

    with open("joke.png", "wb") as file:
        file.write(image.content)

    print("Image saved successfully!")

else:
    print("No jokes found!")