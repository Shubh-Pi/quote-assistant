import requests

messages = [
    "I need 5 standing desks",
    "How long does delivery take?",
    "Can I pay cash on delivery?",
    "What warranty does a monitor have?",
    "hello",
    "What is the capital of France?",
    "do you sell tables?",
    "Do you have 20 office chairs? Is delivery free for that?",
]

for m in messages:
    r = requests.post("http://127.0.0.1:5000/ask", json={"message": m}, timeout=180)
    print(r.status_code, m)
    print("   ->", r.json())