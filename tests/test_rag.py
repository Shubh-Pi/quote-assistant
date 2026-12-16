from assistant.rag import retrieve

TESTS = [
    ("How long does delivery take?", "within Mumbai"),
    ("Do you deliver outside Mumbai?", "other cities"),
    ("Is delivery free?", "free for orders"),
    ("Can I return something?", "returned within 7 days"),
    ("When will I get my refund?", "Refunds"),
    ("What warranty does the desk have?", "1 year"),
    ("Do you accept UPI?", "UPI"),
    ("Can I pay cash on delivery?", "cash on delivery"),
    ("When can I call support?", "Monday to Saturday"),
    ("How long is a quote valid?", "valid for 7 days"),
    ("Do you sell laptops?", None),
    ("What is the capital of France?", None),
    ("Do you sell tables?", None),
    ("Can I buy a gaming chair?", None),
    ("Who owns the shop?", None),
    ("What is your Wi-Fi password?", None),
    ("Do you have a physical store?", None),
    ("Tell me a joke", None),
]

if __name__ == "__main__":
    top1 = top3 = answerable = 0
    for question, expected in TESTS:
        hits = retrieve(question)
        best_text, best_score = hits[0]
        if expected is None:
            print(f"NO ANSWER | {question} -> best score {best_score:.2f}: {best_text[:50]}")
            continue
        answerable += 1
        in1 = expected in hits[0][0]
        in3 = any(expected in text for text, _ in hits)
        top1 += in1
        top3 += in3
        print(f"{'TOP1' if in1 else ('TOP3' if in3 else 'MISS')} | {question} -> score {best_score:.2f}")
        
        
    print()
    print(f"Right chunk ranked first: {top1} / {answerable}")
    print(f"Right chunk in top 3:     {top3} / {answerable}")