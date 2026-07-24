import requests

url = "https://jsonplaceholder.typicode.com/users"
resp = requests.get(url)

# HTTP Headers
print(resp.headers)

# HTTP Body
print(resp.text)

print(resp.status_code)
print(resp.json)