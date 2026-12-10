# R40-T005: launch configuration validation (offline service adapter)

A lab simulation of the operations side of the lifecycle. It validates a local server-launch configuration, produces a redacted summary, and passes the result to a launcher interface. The local adapter records calls and never starts a process.

**Simulation only.** The launcher is a callable interface with a deterministic local adapter. No process is launched, and no real service, cloud resource, or network call is used. The issue's rules (command required, argument list required, values redacted) are this example's own, not rules stated in the lesson.

**What the mock does not establish:** whether the command exists on the machine, whether the server starts, whether environment variables are set in a real environment, or how a real service handles a failed launch. Those are real-service behaviors that this adapter does not test.

## Rules

- A missing or blank `command` fails.
- `args` given as a single string fails. It must be a list of strings.
- A valid record produces a summary. Environment variable names are shown with values replaced by `<redacted>`.
- A valid record is passed to the launcher. An invalid record never reaches it.

## Run

```bash
python3 14-the-generative-ai-application-lifecycle/applied-labs/r40-t005/example.py
```

Expected output:

```
recorded, not launched
{'command': 'python', 'args': ['server.py'], 'env': {'API_KEY': '<redacted>'}}
```

## Check

```bash
python3 -m unittest discover -s 14-the-generative-ai-application-lifecycle/applied-labs/r40-t005 -p "test_*.py"
```

Expected: `Ran 8 tests` and `OK`, exit code 0.
