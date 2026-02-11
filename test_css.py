import requests
import sys

try:
    print("Attempting to fetch CSS from localhost:8080...")
    response = requests.get('http://127.0.0.1:8080/static/style.css')
    print(f"Status Code: {response.status_code}")
    if response.status_code == 200:
        print("CSS Content Preview:")
        print(response.text[:200])
    else:
        print("Failed to fetch CSS.")
except Exception as e:
    print(f"Error: {e}")
