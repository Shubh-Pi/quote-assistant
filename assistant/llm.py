import os
import time

import requests

from assistant.config import CHAT_MODEL, OLLAMA_URL

BACKEND = os.environ.get("LLM_BACKEND", "ollama")
GEMINI_MODEL = os.environ.get("GEMINI_MODEL", "")

_gemini_client = None
_last_call = 0.0
MIN_GAP = 4.5
class LLMError(Exception):
    """Raised when the model cannot be reached or returns an error."""
    
def _ollama(prompt, temperature, max_tokens):
    options = {"temperature": temperature, "num_ctx": 2048}
    if max_tokens is not None:
        options["num_predict"] = max_tokens
    r = requests.post(
        f"{OLLAMA_URL}/api/generate",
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

def _gemini(prompt, temperature, attempts=2):
    global _gemini_client, _last_call
    if not GEMINI_MODEL:
        raise LLMError("Set GEMINI_MODEL to a model name from Google AI Studio")
    from google import genai
    from google.genai import types
    
    if _gemini_client is None:
        _gemini_client = genai.Client(
            http_options=types.HttpOptions(
                timeout=30000,  # 30 seconds, in milliseconds
                retry_options=types.HttpRetryOptions(attempts=1),
            )
        )
    config = types.GenerateContentConfig(temperature=temperature)
    last = None
    for attempt in range(attempts):
        pause = MIN_GAP - (time.monotonic() - _last_call)
        if pause > 0:
            time.sleep(pause)
        _last_call = time.monotonic()
        try:
            response = _gemini_client.models.generate_content(
                model=GEMINI_MODEL, contents=prompt, config=config
            )
            return response.text or ""
        except Exception as e:
            last = e
            time.sleep(20 if "429" in str(e) else 2)
    raise LLMError(f"Gemini request failed after {attempts} tries: {last}")

def llm(prompt, temperature=0, max_tokens=None):
    if BACKEND == "gemini":
        return _gemini(prompt, temperature)
    return _ollama(prompt, temperature, max_tokens)
    

