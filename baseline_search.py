import sys
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from load_corpus import documents, ds

if len(sys.argv) < 2:
    print("Usage: python baseline_search.py \"your query\"")
    sys.exit(1)

query = sys.argv[1]

vectorizer = TfidfVectorizer()
doc_vectors = vectorizer.fit_transform(documents)
query_vector = vectorizer.transform([query])

scores = cosine_similarity(query_vector, doc_vectors).flatten()
top_indices = scores.argsort()[::-1][:5]

print(f"Query: \"{query}\"")
for rank, idx in enumerate(top_indices, start=1):
    rating = ds.iloc[idx]["rating"]
    snippet = " ".join(documents[idx].split())[:140]
    print(f"{rank}. (score {scores[idx]:.3f}) [Rating: {rating}/5] {snippet}...")
