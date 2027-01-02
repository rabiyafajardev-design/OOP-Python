import requests

url = "https://api.github.com/users/python"

response = requests.get(url, timeout = 10)

print(response.status_code)
# 200 = ok

data = response.json()
 # JSON---> dict
print(data["name"])
print("public repos: ", data["public_repos"])