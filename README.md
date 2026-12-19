# Quote and Stock Assistant

A small assistant for a pretend shop. A customer writes a message in plain
English, and it either returns a quote or answers a policy question.
It runs locally with Ollama (qwen3:4b-instruct for understanding and answering,
nomic-embed-text for search). A hosted model (Google Gemini) can be switched on
as an option.

## How it works
message -> LLM extracts {product, qty} as JSON
  - product found: Python looks it up in SQLite, checks stock, saves a quote
  - no product: the question is matched against shop policy lines (embeddings,
    cosine similarity) and the model answers from the best matches only
  - nothing relevant found: a polite fallback, not an invented answer

The model never writes SQL. Only the code touches the database, using
parameterized queries. Every request is logged with its route and response time.
If the model returns a quantity the customer never stated, the code clears it
(for example, "Is the desk available?" must not become a quote for 1 desk).

## Results
- Extraction, 25 messages (typos, Hinglish, number words, a prompt-injection
  attempt). Local model: 24/25 at first, 25/25 after one prompt change. These
  messages were used for tuning.
- Local vs hosted on 13 messages not used for tuning: local 13/13, hosted
  (gemini-3.1-flash-lite) 11/13. Both hosted misses assumed a quantity of 1 when
  none was given, the same mistake as in its 25-message run (24/25). I added a
  prompt rule and a code guard for it. After that both backends score 25/25 and
  13/13, but the 13 messages are no longer a clean test, because I fixed against them.
- Retrieval, 10 policy questions: the right line ranked first 7/10 at first and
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
  whole policy answer from about 6 s to about 1.7 s.
- Hosted backend speed: the 13 unseen messages took about 56 s hosted and 11 s
  locally. Most of the hosted time is a 4.5 s gap I add between calls, because
  the Gemini free tier allows 15 requests per minute per model. The code also
  waits after a rate-limit error (429) and times out after 30 s. The larger flash
  models timed out (504) on my account, so I used a lite model.
- Tested with Postman: POST /ask returns 200 with a reply, and 400 for bad input.

## Limitations
- One intent per message. "Do you have 20 chairs and is delivery free?" gets only
  the quote.
- Product names are matched by whole words, so a typo like "offce chair" is not found.
- The quantity guard knows digits, English number words and a few Hindi ones. A
  number word it does not know is dropped and the assistant asks "how many?".
- The prompt was written and tuned on the local model first, so the comparison
  with the hosted model is not a fair ranking.
- The tests print results for me to read. They are not automatic pass/fail checks.
- Quotes do not reduce stock.
- The policy is a short, made-up text file.

## Run it
pip install -r requirements.txt
python create_db.py
ollama pull qwen3:4b-instruct
ollama pull nomic-embed-text
python app.py

Then POST {"message": "I need 5 standing desks"} to http://127.0.0.1:5000/ask

Optional hosted model: create a file named .env in the project folder (it is in
.gitignore, so it is never committed) containing

GEMINI_API_KEY=your_key_here
GEMINI_MODEL=gemini-3.1-flash-lite

then set LLM_BACKEND=gemini before running. Without it the local model is used.

## Project layout
app.py            Flask API
create_db.py      creates the SQLite database in data/
assistant/        extraction, stock and quotes, policy search, logging, settings
data/             shop policy text (the database is created here)
tests/            python -m tests.test_extract, tests.test_holdout, tests.test_rag,
                  tests.test_shop, tests.try_api
scripts/          python -m scripts.analytics, scripts.profile_stages,
                  scripts.test_latency, scripts.list_gemini_models

Run the commands above from the project root.