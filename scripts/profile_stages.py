import time

from assistant.extract import extract
from assistant.rag import retrieve, answer_policy

QUESTION = "How long does the delivery take?"

def timed(label, fn, *args):
    start = time.perf_counter()
    result = fn(*args)
    print(f"{label:28} {time.perf_counter() - start:6.2f} s")
    return result

print("Run 1 (may include model loading):")
timed("extract (LLM call)", extract, QUESTION)
timed("embed + retrieve", retrieve, QUESTION)
timed("answer_policy (all steps)", answer_policy, QUESTION)

print("\nRun 2 (models already loaded):")
timed("extract (LLM call)", extract, QUESTION)
timed("embed + retrieve", retrieve, QUESTION)
timed("answer_policy (all steps)", answer_policy, QUESTION)