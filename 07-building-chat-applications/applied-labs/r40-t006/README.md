# R40-T006: chat message streaming state (baseline, then refactor)

A lab simulation of one chat message moving through pending, streaming, complete, and error states, with a stable message ID. The baseline was written first. Then one responsibility, adding a chunk to the text, was extracted into `append_text`. The tests show the two versions give identical results on the same inputs.

**Simulation only.** Chunks are fixed fixtures passed in by the caller, not output from a model. No chat service, network call, API key, or model is used. The lesson's examples use the OpenAI and Azure OpenAI APIs, which this example does not call. It says nothing about real chat performance or model quality.

## Files

- `baseline.py`: the version before the refactor, kept so the tests can compare
- `example.py`: the refactored version, with `append_text` extracted
- `test_example.py`: the contract checks and the before/after equivalence checks

## Fixture

- Chunks `["Hello, ", "world."]`, which should give `Hello, world.`
- Chunks `["Hello, ", "world.", "more"]` with an error after two chunks, which should keep `Hello, world.` and add the error marker
- Chunks `["a"]` and `[]`, used in the equivalence checks

## Run

```bash
python3 07-building-chat-applications/applied-labs/r40-t006/example.py
```

Expected output: `msg-1 [complete] Hello, world.`

## Check

```bash
python3 -m unittest discover -s 07-building-chat-applications/applied-labs/r40-t006 -p "test_*.py"
```

Expected: `Ran 6 tests` and `OK`, exit code 0.
