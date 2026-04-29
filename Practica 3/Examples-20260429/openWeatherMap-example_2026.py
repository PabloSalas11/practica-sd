import requests

mykey = "XXXX"

params = {"q": "Cadiz,ES", "appid": mykey, "units": "metric"}

resp = requests.get("https://api.openweathermap.org/data/2.5/weather", params=params, timeout=10)

print("Status code:", resp.status_code)

resp.raise_for_status()
json_data = resp.json()

print("Temperature:", json_data["main"]["temp"])
print("Raw data:", json_data)