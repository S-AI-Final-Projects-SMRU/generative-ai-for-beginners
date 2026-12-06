# R40-T004: retrieval with source attribution (lexical test double, trace)

A lab simulation of the retrieval stage in RAG. It searches three local documents, records the intermediate state of each step, and checks that the final output follows from that state.

**Lexical test double, not a production vector search.** There are no embeddings, no vector index, no chunking, and no LLM. "ocean" does not match "sky", even though they are related. The lesson's "best information they can get" fallback is not implemented: this example returns an empty list when nothing matches.

## Fixture

- A = "red apple"
- B = "green apple"
- C = "blue sky"

## Trace for "red apple"

- Query words: `['apple', 'red']`
- Scores: A = 2, B = 1, C = 0
- Kept (score above zero): `['A', 'B']`
- Final order: `['A', 'B']`

## Invariant

The returned IDs equal the kept documents, sorted by score (highest first), then by ID. A document with score 0 is never returned.

## Run

```bash
python3 15-rag-and-vector-databases/applied-labs/r40-t004/example.py
```

Expected output:

```
['A', 'B']
[]
```

## Check

```bash
python3 -m unittest discover -s 15-rag-and-vector-databases/applied-labs/r40-t004 -p "test_*.py"
```

Expected: `Ran 8 tests` and `OK`, exit code 0.

