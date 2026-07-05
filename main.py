import requests


#response= requests.get("https://jsonplaceholder.typicode.com/posts/1")
#print(response)
#print(response.status_code)
#print(response.text)

#response= requests.get("https://pokeapi.co/api/v2/pokemon/pikachu")


#print("Status",response.status_code)
#data = response.json()
#print(data)
#print("pokemon:",data["name"])
#print("Boyi:",data["height"])
#print("Ogirligi:",data["weight"])
"""
url="https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 40.49,
    "longitude": 71.79,
    "current": "temperature_2m,wind_speed_10m",
    "timezone": "auto",



response= requests.get(url,params=params)
data =response.json()
#print(data)
print("Vaqt mintaqasi:", data["timezone"])
print("Harorat:", data["current"]["temperature_2m"] )
print("Shamol tezligi:", data["current"]["wind_speed_10m"])
print("Vaqt:", data["current"]["time"])
print("Kenglik:", data["latitude"])
print("Uzunlik:", data["longitude"])
print("Yaratish vaqti :", data["generationtime_ms"])
print("UTC farqi :", data["utc_offset_seconds"])
print("Vaqt mintaqasi qisqartmasi:", data["timezone_abbreviation"])
print("Balandlik:", data["elevation"]),
"""


url= ("https://jsonplaceholder.typicode.com/posts")
payload={
    "title":"Dars",
    "body":"Reauests Kutubxonasi",
    "userld":1,

}

response= requests.get(url,json = payload)
print(response.status_code)
print(response.json())