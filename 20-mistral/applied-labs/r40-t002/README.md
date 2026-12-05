# R40-T002: lexical test double for retrieval

A tiny retriever over three local documents. It scores each document by how many lowercase words it shares with the query, drops documents with no shared words, and sorts ties by document ID.

**Lexical test double, not a production vector search.** There are no embeddings, no vector index, no model, and no semantic matching. "ocean" does not match "sky", even though they are related.

## Fixture

- A = "red apple"
- B = "green apple"
- C = "blue sky"

## Cases

- Smallest valid: `search("red apple")` returns `["A", "B"]`. A shares two words, B shares one.
- Boundary: a document with zero shared words is excluded. Score 0 means no match, so C is not returned.
- Boundary: a query with no shared words returns `[]`. This is a valid search with no hits, not an error.
- Invalid: an empty, whitespace-only, or non-string query raises `ValueError`.

## Run

```bash
python3 20-mistral/applied-labs/r40-t002/example.py
```

Expected output:

```
['A', 'B']
[]
```

## Check

```bash
python3 -m unittest discover -s 20-mistral/applied-labs/r40-t002 -p "test_*.py"
```

Expected: `Ran 9 tests` and `OK`, exit code 0.
