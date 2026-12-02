import os
import pandas as pd
from datasets import load_dataset

CSV_PATH = "data/reviews.csv"
N_DOCS = 10_000
MIN_WORDS = 50

if not os.path.exists(CSV_PATH):
    os.makedirs("data", exist_ok=True)
    stream = load_dataset("dhmeltzer/goodreads_train", split="train", streaming=True)
    stream = stream.shuffle(seed=42, buffer_size=50_000)
    rows = []
    for r in stream:
        text = r["review_text"]
        if r["rating"] >= 1 and len(text.split()) >= MIN_WORDS:  # rating 0 = no rating
            rows.append({"rating": r["rating"], "review_text": text})
        if len(rows) == N_DOCS:
            break
    pd.DataFrame(rows).to_csv(CSV_PATH, index=False)

ds = pd.read_csv(CSV_PATH)
documents = ds["review_text"].tolist()

print(f"Loaded {len(documents)} documents")
n_tokens = sum(len(d.split()) for d in documents)
print(f"{len(documents)} documents, {n_tokens} tokens, {n_tokens // len(documents)} tokens/doc on average")
