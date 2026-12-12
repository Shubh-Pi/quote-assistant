import requests

MODEL = "qwen3:4b-instruct"

def llm(prompt, temperature=0):
    r = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": MODEL, 
            "prompt": prompt, 
            "stream": False,
            "options": {"temparture" : temperature},
        },
        timeout=120,
    )
    r.raise_for_status()
    return r.json()["response"]

