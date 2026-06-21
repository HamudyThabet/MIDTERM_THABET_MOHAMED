import requests
from config import ACCESS_TOKEN, ROOM_ID

url = "https://webexapis.com/v1/messages"

headers = {
    "Authorization": f"Bearer {ACCESS_TOKEN}",
    "Content-Type": "application/json"
}

data = {
    "roomId": ROOM_ID,
    "text": "Hello from Python script"
}

try:
    response = requests.post(url, headers=headers, json=data)
    print("Status Code:", response.status_code)
    print(response.json())
except Exception as e:
    print("Error:", e)
