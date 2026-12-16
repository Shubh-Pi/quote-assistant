import sqlite3

from assitant.config import DATA_DIR, DB_PATH

DATA_DIR.mkdir(exist_ok=True
               )
db = sqlite3.connect(DB_PATH)
db.executescript("""
DROP TABLE IF EXISTS quotes;
DROP TABLE IF EXISTS products;

CREATE TABLE products (
    sku   TEXT PRIMARY KEY,
    name  TEXT,
    price INTEGER,
    stock INTEGER
);

CREATE TABLE quotes (
    quote_id   INTEGER PRIMARY KEY AUTOINCREMENT,
    sku        TEXT,
    qty        INTEGER,
    total      INTEGER,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO products VALUES
    ('CH-01', 'Office chair', 4500, 35),
    ('DK-02', 'Standing desk', 12000, 8),
    ('LP-03', 'Laptop stand', 900, 120),
    ('MN-04', 'Monitor 24 inch', 9500, 0);
""")
db.commit()

for row in db.execute("SELECT * FROM products"):
    print(row)
db.close()