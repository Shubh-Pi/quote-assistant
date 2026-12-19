import sqlite3
import time

from flask import Flask, request, jsonify
import requests

from assistant.extract import extract
from assistant.log import init_log, log_request
from assistant.rag import answer_policy, get_chunk_vectors
from assistant.shop import make_quote
from assistant.llm import LLMError

app = Flask(__name__)
init_log()
try:
    get_chunk_vectors()
except (requests.RequestException, LLMError):
    pass

FALLBACK = (
    "I can help with prices and stock, and with questions about  "
    "delivery, returns, payment and warranty."
)


@app.post("/ask")
def ask():
    body = request.get_json(silent=True) or {}
    message = body.get("message")
    
    if not isinstance(message, str) or not message.strip():
        return jsonify({"error": 'Send JSON like {"message": "Your question here"}'}), 400
    
    started = time.perf_counter()
    try:
        data = extract(message)
        if data is None:
            route = "unreadable"
            reply =  "Sorry, I don't understand that. Could you rephrase?"
        else:
            product = data.get("product")
            if isinstance(product, str) and product.strip():
                route = "quote"
                reply = make_quote(product, data.get("qty"))
            else:
                policy_reply = answer_policy(message)
                route = "policy" if policy_reply else "fallback"
                reply = policy_reply or FALLBACK
    except (requests.RequestException, LLMError):
        return jsonify({"error": "The language model service is not available. Is Ollama running?"}), 503
      
    elapsed_ms = int((time.perf_counter() - started) * 1000)
    try:
        log_request(message, route, reply, elapsed_ms)
    except sqlite3.Error:
        pass
    
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=False)