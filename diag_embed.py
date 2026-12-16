import requests

r = requests.post(
    "http://localhost:11434/api/embed",
    json={"model": "nomic-embed-text", "input": ["search_query: hello"]},
    timeout=120,
)
print("status:", r.status_code)
data = r.json()
print("keys:", list(data.keys()))

e = data.get("embeddings")
print("type of embeddings:", type(e))
print("length:", len(e) if e is not None else None)
if e:
    print("type of first item:", type(e[0]))
    if isinstance(e[0], list):
        print("length of first vector:", len(e[0]))