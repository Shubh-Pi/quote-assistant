import time

import assistant.config  # loads .env
from google import genai
from google.genai import types

MODELS = [
    "gemini-3.5-flash-lite",
    "gemini-3.1-flash-lite",
    "gemini-2.5-flash-lite",
    "gemini-2.5-flash",
    "gemini-3.5-flash",
    "gemini-3.6-flash",
]

client = genai.Client(
    http_options=types.HttpOptions(
        timeout=20000,  # 20 seconds, in milliseconds
        retry_options=types.HttpRetryOptions(attempts=1),
    )
)

for name in MODELS:
    start = time.perf_counter()
    try:
        r = client.models.generate_content(model=name, contents="Reply with the single word: ready")
        print(f"{name:26} OK     {time.perf_counter() - start:5.2f} s -> {r.text!r}")
    except Exception as e:
        print(f"{name:26} FAILED {time.perf_counter() - start:5.2f} s -> {type(e).__name__}: {str(e)[:80]}")