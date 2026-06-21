import requests
from config import ACCESS_TOKEN, ROOM_ID

url = "https://webexapis.com/v1/memberships"

headers = {
    "Authorization": f"Bearer {ACCESS_TOKEN}",
    "Content-Type": "application/json"
}

data = {
    "roomId": ROOM_ID,
    "personEmail": "hamudybluesky@gmail.com"
}

response = requests.post(url, headers=headers, json=data)
print(response.status_code)
print(response.json())
