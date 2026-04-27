import requests
import json
import os

url = "https://data.police.uk/api/crimes-street/all-crime?lat=52.629729&lng=1.131592"

response = requests.get(url)
data = response.json()

os.makedirs("data/bronze/crime", exist_ok=True)

with open("data/bronze/crime/crime_data.json", "w") as f:
    json.dump(data, f)

print("Crime data saved successfully!")