import requests

url = "http://127.0.0.1:8000/predict"

post = {
    "text": "This internship is very interesting."
}

response = requests.post(url, json=post)

print(response.json())