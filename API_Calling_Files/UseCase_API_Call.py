import requests

api_url = "http://127.0.0.1:8000/users"
headers = {"x-api-key": "123456abcdef"}  # Or Bearer token if using that

try:
    resp = requests.get(api_url, headers=headers, timeout=5)  # timeout avoids hanging
    if resp.status_code == 200:
        print("Data received:", resp.json())
    elif resp.status_code == 401:
        print("Unauthorized: Invalid API Key or Bearer Token")
    else:
        print(f"Error {resp.status_code}: {resp.text}")
except requests.exceptions.ConnectionError:
    print("No connection: API server is not running or unreachable")
except requests.exceptions.Timeout:
    print("Request timed out: API server is not responding")
except Exception as e:
    print(f"An unexpected error occurred: {str(e)}")