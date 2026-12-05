# R40-T001: streaming message states (local simulation)

A local example of one AI response moving through pending, streaming, complete, and error states, with a stable message ID. When a response fails partway, the text already received is kept and an error marker is added.

**Simulation only.** Chunks are fixed fixtures passed in by the caller, not output from a model. No network, model download, paid service, GPU, or device is used. This says nothing about real streaming performance or model quality.

## Files

- `example.py`: the `Message` class and `run_simulation` function
- `test_example.py`: unit tests for normal, error, and rejected-chunk cases

## Run

```bash
python3 12-designing-ux-for-ai-applications/applied-labs/r40-t001/example.py
```

Expected output: `msg-1 [complete] Hello, world.`

## Check

```bash
python3 -m unittest discover -s 12-designing-ux-for-ai-applications/applied-labs/r40-t001 -p "test_*.py"
```

Expected: `Ran 5 tests` and `OK`, exit code 0.
