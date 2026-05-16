import requests

url = "https://jsonplaceholder.typicode.com/posts"


data = {
    "phone": '076736733',
    "message":"Hello from fake APU",
    "city":"wardak"
}

# respose = requests.post(url, json=data)
respose = requests.get(url, json=data)

print(f'status Code: {respose.status_code}')
print(f'Respose Data: {respose.json()}')