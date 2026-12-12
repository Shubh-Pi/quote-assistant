from flask import Flask, request, jsonify

from extract import extract
from shop import make_quote

app = Flask(__name__)

@app.post("/ask")
def ask():
    body = request.get_json(silent=True) or {}
    message = body.get("message")
    
    if not isinstance(message, str) or not message.strip():
        return jsonify({"error": 'Send JSON like {"message": "Your question here"}'}), 400
    
    data = extract(message)
    if data is None:
        return jsonify({"reply": "Sorry, I don't understand that. Could you rephrase?"})
    
    product = data.get("product")
    if isinstance(product, str) and product.strip():
        reply = make_quote(product, data.get("qty"))
    else:
        reply = "I can help with prices and stock. Which product are you looking for?"
        
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=False)