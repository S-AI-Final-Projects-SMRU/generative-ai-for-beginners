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



def trace(query, documents=DOCUMENTS):
    """Record each intermediate state of search(), for the same inputs.

    Steps: normalized query words, per-document overlap scores, the
    documents kept (score above zero), and the final sorted order.
    """
    if not isinstance(query, str) or not query.strip():
        raise ValueError("query must be a non-empty string")
    query_words = words(query)
    scores = {doc_id: len(query_words & words(text)) for doc_id, text in documents.items()}
    kept = [doc_id for doc_id in documents if scores[doc_id] > 0]
    final = sorted(kept, key=lambda doc_id: (-scores[doc_id], doc_id))
    return {
        "query_words": sorted(query_words),
        "scores": scores,
        "kept": kept,
        "final": final,
    }

if __name__ == "__main__":
    print(search("red apple"))
    print(search("ocean"))



