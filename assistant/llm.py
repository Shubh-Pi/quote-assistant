import requests

from assistant.config import CHAT_MODEL, OLLAMA_URL

def llm(prompt, temperature=0, max_tokens=None):
    options = {"temperature": temperature, "num_ctx": 2048}
    if max_tokens is not None:
        options["num_predict"] = max_tokens
    r = requests.post(
        "http://127.0.0.1:11434/api/generate",
        json={
            "model": CHAT_MODEL, 
            "prompt": prompt, 
            "stream": False,
            "keep_alive": "30m",
            "options": options,
        },
        timeout=120,
    )
    r.raise_for_status()
    return r.json()["response"]

