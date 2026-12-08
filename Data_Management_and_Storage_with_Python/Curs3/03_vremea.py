import requests

url = "https://api.open-meteo.com/v1/forecast?latitude=44.43&longitude=26.10&current=temperature_2m&hourly=temperature_2m&past_hours=12&forecast_hours=13&timezone=Europe%2FBucharest"

response = requests.get(url)
data = response.json()

current_temperature = data["current"]["temperature_2m"]

hours = data["hourly"]["time"]
temperatures = data["hourly"]["temperature_2m"]

print("Vremea in Bucuresti")
print(f"Temperatura actuala: {current_temperature} °C")

print("\nUltimele 12 ore:")

for i in range(12):
    print(f"{hours[i]} | {temperatures[i]} °C")

print("\nOra curenta:")
print(f"{hours[12]} | {temperatures[12]} °C")

print("\nUrmatoarele 12 ore:")

for i in range(13, 25):
    print(f"{hours[i]} | {temperatures[i]} °C")