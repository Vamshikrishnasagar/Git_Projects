import requests

apu_url = "http://127.0.0.1:8000/users"
resp = requests.get(apu_url)
if resp.status_code == 200:
    print(resp.json())
else:    print(f"Error: {resp.status_code} - {resp.text}")


import requests

api_url = "http://127.0.0.1:8000/users_api_key"
headers = {"x-api-key": "123456abcdef"}  # Your API Key

resp = requests.get(api_url, headers=headers)

if resp.status_code == 200:
    print(resp.json())
else:
    print(f"Error: {resp.status_code} - {resp.text}")

import requests

api_url = "http://127.0.0.1:8000/users_api_token"
headers = {"Authorization": "Bearer abcdef123456"}  # Your Bearer Token

resp = requests.get(api_url, headers=headers)
if resp.status_code == 200:
    print(resp.json())
else:
    print(f"Error: {resp.status_code} - {resp.text}")