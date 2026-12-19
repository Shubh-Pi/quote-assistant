import os
import time

import assistant.config  # loads .env
from google import genai
from google.genai import types

client = genai.Client(
    http_options=types.HttpOptions(
        timeout=30000,  # give up after 30 seconds (the value is in milliseconds)
        retry_options=types.HttpRetryOptions(attempts=1),  # no hidden automatic retries
    )
)
model = os.environ["GEMINI_MODEL"]
print("model:", model)

for i in range(3):
    start = time.perf_counter()
    try:
        r = client.models.generate_content(model=model, contents="Reply with the single word: ready")
        print(f"call {i + 1}: {time.perf_counter() - start:.2f} s -> {r.text!r}")
        print("   tokens:", r.usage_metadata)
    except Exception as e:
        print(f"call {i + 1}: FAILED after {time.perf_counter() - start:.2f} s -> {type(e).__name__}: {str(e)[:300]}")