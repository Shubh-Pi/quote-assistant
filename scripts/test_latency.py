import time
import requests

for host in ("localhost", "127.0.0.1"):
    for i in range(3):
        start = time.perf_counter()
        requests.get(f"http://{host}:11434/api/version", timeout=30)
        print(f"{host:10} try {i + 1}: {time.perf_counter() - start:.2f} s")