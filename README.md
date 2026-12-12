# Quote and Stock Assistant

A small assistant for a pretend shop. A customer writes a message in plain
English. A local LLM (Ollama, qwen3:4b-instruct) turns it into a product and
quantity, and the code checks stock and prices in SQLite and replies with a quote.

## How it works
message -> LLM extracts JSON -> Python looks up SQLite -> quote saved -> reply

The model never writes SQL. It only extracts the product and quantity, and the
code runs parameterized queries.

## Results
Tested the extraction prompt on 25 messages (including typos, Hinglish and a
prompt-injection attempt). Before the prompt change: 24/25 correct. After: 25/25.
Both were tuned on the same 25 messages, so a fresh test set is the next step.

## Run it
pip install -r requirements.txt
python create_db.py
ollama pull qwen3:4b-instruct
python app.py

Then POST {"message": "I need 5 standing desks"} to http://127.0.0.1:5000/ask

## Not done yet
Policy question answering (RAG) and request logging.