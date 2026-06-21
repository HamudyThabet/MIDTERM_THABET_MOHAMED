import requests
from config import ACCESS_TOKEN, MESSAGE_ID, ROOM_ID
url = f"https://webexapis.com/v1/messages/{MESSAGE_ID}"

headers = {
    "Authorization": f"Bearer {ACCESS_TOKEN}",
    "Content-Type": "application/json"
}

data = {
    "roomId": ROOM_ID,
    "text": "Edited from Python"
}

try:
    response = requests.put(url, headers=headers, json=data)
    print(response.status_code)
    print(response.json())
except Exception as e:
    print("Error:", e)
