import requests

messages = [
    "I need 5 standing desks",
    "hello",
    "do you sell tables?",
]

for m in messages:
    r = requests.post("http://127.0.0.1:5000/ask", json={"message": m})
    print(r.status_code,r.json())