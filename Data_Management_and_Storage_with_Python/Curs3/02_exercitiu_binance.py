import requests

url = "https://api.binance.com/api/v3/ticker/price?symbol=ETHUSDT"

response = requests.get(url)
data = response.json()

symbol = data["symbol"]
price = float(data["price"])

print(f"Symbol: {symbol}")
print(f"Pret Ethereum: {price:.2f} USDT")