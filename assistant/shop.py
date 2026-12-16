import sqlite3

from assistant.config import DB_PATH

def singular(word):
    """Very small plural fix: chairs -> chair, office -> office."""
    if len(word) > 3 and word.endswith("s") and not word.endswith("ss"):
        return word[:-1]
    return word


def words(text):
    return {singular(w) for w in text.lower().replace("-", " ").split()}


def find_product(db, product_text):
    """Return every product whose name contains all the words the customer used."""
    wanted = words(product_text)
    if not wanted:
        return []
    matches = []
    for sku, name, price, stock in db.execute("SELECT sku, name, price, stock FROM products"):
        if wanted <= words(name):
            matches.append((sku, name, price, stock))
    return matches


def make_quote(product_text, qty, db_path=DB_PATH):
    db = sqlite3.connect(db_path)
    try:
        matches = find_product(db, product_text)
        
        if not matches:
            return "We do not stock that item."
        
        if len(matches) > 1:
            names = ", ".join([m[1] for m in matches])
            return f"Which one do you mean: {names}?"
        
        sku, name, price, stock = matches[0]
        
        if stock == 0:
            return f"Sorry, {name} is out of stock."
        
        if qty is None:
            return f"{name}: Rs {price} each, {stock} in stock. How many do you like?"
        
        try: qty = int(qty)
        except (TypeError, ValueError):
            return "Please tell me the quantity as a number."
        
        if qty <= 0:
            return "Please tell me a quantity above zero."
        
        if qty > stock:
            return f"Only {stock} {name} in stock."
        
        total = qty * price
        db.execute(
            "INSERT INTO quotes (sku, qty, total) VALUES (?, ?, ?)",
            (sku, qty, total),
        )
        db.commit()
        return f"{qty} x {name}: Rs {total}."

    finally:
        db.close()