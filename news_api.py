import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("NEWS_API_KEY")

url = "https://newsapi.org/v2/top-headlines"

params = {
    "country": "us",
    "apiKey": API_KEY,
    "pageSize": 5
}

response = requests.get(url, params=params)

data = response.json()

if data["status"] == "ok":
    for article in data["articles"]:
        print(article["title"])
else:
    print("Error:", data)