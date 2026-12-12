import requests

MODEL = "qwen3:4b-instruct"

def llm(prompt):
    r = requests.post(
        "http://localhost:11434/api/generate",
        json={"model": MODEL, "prompt": prompt, "stream": False},
        timeout=120,
    )
    r.raise_for_status()
    return r.json()["response"]

print(llm("Reply with the single word: ready"))