import requests
from config import ACCESS_TOKEN

url = "https://webexapis.com/v1/recordings"

headers = {
    "Authorization": f"Bearer {ACCESS_TOKEN}"
}

response = requests.get(url, headers=headers)
print(response.status_code)
print(response.json())
