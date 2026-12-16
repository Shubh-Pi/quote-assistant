# Quote and Stock Assistant

A small assistant for a pretend shop. A customer writes a message in plain
English, and it either returns a quote or answers a policy question.
It runs locally with Ollama: qwen3:4b-instruct for understanding and answering,
and nomic-embed-text for search.

## How it works
message -> LLM extracts {product, qty} as JSON
  - product found: Python looks it up in SQLite, checks stock, saves a quote
  - no product: the question is matched against shop policy lines (embeddings,
    cosine similarity) and the model answers from the best matches only
  - nothing relevant found: a polite fallback, not an invented answer

The model never writes SQL. Only the code touches the database, using
parameterized queries. Every request is logged with its route and response time.

## Results
- Extraction: 25 test messages (typos, Hinglish, number words, a prompt-injection
  attempt). 24/25 at first, 25/25 after one prompt change. The same messages were
  used for tuning and testing, so a fresh test set is the next step.
- Retrieval: 10 policy questions. The right line ranked first 7/10 at first and
  8/10 after rewriting the lines as one labelled topic each. It was in the top 3
  for 10/10.
- A similarity threshold of 0.70 separates real questions (lowest score 0.73) from
  questions with no answer in the policy (highest score 0.65). Eight no-answer
  examples is a small sample.
- Speed: policy answers took about 6 s. Timing each stage showed a fixed ~2 s
  delay on every call to "localhost" (it was fast with 127.0.0.1), and a
  misspelled Ollama option name meant temperature, context size and token limits
  were silently not applied. After fixing both and keeping the models loaded,
  extraction went from 2.8 s to 0.56 s, embedding from 2.1 s to 0.05 s, and a
  whole policy answer from about 6 s to about 1.7 s. Extraction stayed at 25/25.
- Tested with Postman: POST /ask returns 200 with a reply, and 400 for bad input.

## Limitations
- One intent per message. "Do you have 20 chairs and is delivery free?" gets only
  the quote.
- Product names are matched by whole words, so a typo like "offce chair" is not found.
- Quotes do not reduce stock.
- The policy is a short, made-up text file.

## Run it
pip install -r requirements.txt
python create_db.py
ollama pull qwen3:4b-instruct
ollama pull nomic-embed-text
python app.py

Then POST {"message": "I need 5 standing desks"} to http://127.0.0.1:5000/ask

## Project layout
app.py            Flask API
create_db.py      creates the SQLite database in data/
assistant/        extraction, stock and quotes, policy search, logging, settings
data/             shop policy text (the database is created here)
tests/            python -m tests.test_extract, tests.test_rag, tests.test_shop, tests.try_api
scripts/          python -m scripts.analytics, scripts.profile_stages, scripts.test_latency

Run the commands above from the project root.