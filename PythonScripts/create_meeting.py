import requests
from config import ACCESS_TOKEN

url = "https://webexapis.com/v1/meetings"

headers = {
    "Authorization": f"Bearer {ACCESS_TOKEN}",
    "Content-Type": "application/json"
}

data = {
    "title": "DevOps Meeting",
    "start": "2026-06-25T09:00:00Z",
    "end": "2026-06-25T10:00:00Z"
}

response = requests.post(url, headers=headers, json=data)
print(response.status_code)
print(response.json())
