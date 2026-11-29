import requests

url = "http://127.0.0.1:8000/suppliers/SUP001"
payload = {
  "name": "Apex Supplies L.",
  "phone": "+91-9876543210",
  "email": "contact@apexsupplies.com"
}

# Using the 'json' parameter automatically sets the Content-Type header
response = requests.patch(url,json=payload)

print(response.status_code)
try:
    print(response.json())
except Exception:
    print(response)