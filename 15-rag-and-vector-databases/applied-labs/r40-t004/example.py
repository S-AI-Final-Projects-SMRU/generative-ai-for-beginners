"""Lexical test double for retrieval, with a recorded trace.

Lab simulation only. This is NOT a production vector search. It scores
documents by shared lowercase words. There are no embeddings, no vector
index, and no semantic matching: "ocean" will not match "sky".
"""

DOCUMENTS = {
    "A": "red apple",
    "B": "green apple",
    "C": "blue sky",
}


def words(text):
    return set(text.lower().split())


def search(query, documents=DOCUMENTS):
    if not isinstance(query, str) or not query.strip():
        raise ValueError("query must be a non-empty string")
    query_words = words(query)
    scored = []
    for doc_id, text in documents.items():
        score = len(query_words & words(text))
        if score > 0:
            scored.append((-score, doc_id))
    scored.sort()
    return [doc_id for _, doc_id in scored]


if __name__ == "__main__":
    print(search("red apple"))
    print(search("ocean"))
