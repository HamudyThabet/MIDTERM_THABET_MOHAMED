import requests
from config import ACCESS_TOKEN, MESSAGE_ID

url = f"https://webexapis.com/v1/messages/{MESSAGE_ID}"

headers = {
    "Authorization": f"Bearer {ACCESS_TOKEN}"
}

try:
    response = requests.delete(url, headers=headers)

    print("Status Code:", response.status_code)

    if response.status_code == 204:
        print("Message deleted successfully.")
    else:
        print("Failed to delete message.")
        print(response.text)

except Exception as e:
    print("Error:", e)
