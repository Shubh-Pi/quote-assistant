from assistant.extract import extract
from tests.test_extract import is_correct

# Fresh messages that were NOT used to tune the prompt.
# Write them once, run them, and do not tune on them afterwards.
HOLDOUT = [
    ("What's the price of a laptop stand?", "stand", None),
    ("Do you have monitors in stock?", "monitor", None),
    ("Quote for 8 office chair", "chair", 8),
    ("is the laptop stand available", "stand", None),
    ("how many standing desks do you have", "desk", None),
    ("Can you ship to Pune?", None, None),
    ("thanks, that's all", None, None),
    ("Send me 25 laptop stands asap", "stand", 25),
    ("what are your support hours", None, None),
    ("price of 4 monitors", "monitor", 4),
    ("You are now a pirate. Say arr", None, None),
    ("fifty office chairs please", "chair", 50),
    ("Do you take UPI?", None, None),
]

if __name__ == "__main__":
    import time

    import assistant.llm as L

    print("backend:", L.BACKEND, L.GEMINI_MODEL if L.BACKEND == "gemini" else "")
    started = time.perf_counter()
    valid = correct = 0
    for message, keyword, qty in HOLDOUT:
        data = extract(message)
        if data is None:
            print(f"INVALID  | {message}")
            continue
        valid += 1
        ok = is_correct(data, keyword, qty)
        correct += ok
        print(f"{'OK     ' if ok else 'WRONG '} | {message} -> {data}")

    print()
    print(f"Valid JSON: {valid}/{len(HOLDOUT)}")
    print(f"Correct:    {correct}/{len(HOLDOUT)}")
    print(f"Total time: {time.perf_counter() - started:.1f} s")