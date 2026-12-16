from assistant.shop import make_quote

CASES = [
    ("office chairs", 20),
    ("office chair", 20),
    ("standing desks", 5),
    ("laptop stands", 100),
    ("monitors", 2),
    ("chairs", 30),
    ("chairs", 40),
    ("standing desk", None),
    ("stand", 3),
    ("table", None),
    ("chair", 0),
    ("laptop stand", "abc"),
    ("standing desk", 8),
    ("standing desk", 9),
]

for product, qty in CASES:
    print(f"{product!r:20} qty={qty!r:6} -> {make_quote(product, qty)}")