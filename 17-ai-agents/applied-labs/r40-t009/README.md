# R40-T009: typed tool dispatch (local contract fixture)

A lab simulation of the dispatch step in an agent. A JSON-style request names a tool and its arguments. The dispatcher runs only tools on an explicit allowlist, checks that `a` and `b` are numbers, and returns a structured result or error.

**Local contract fixture, not an MCP transport and not a real agent framework.** No model chooses the tool, and no network call, service, or model is used. The allowlist, the numeric check, and the error envelope are this example's own; the lesson does not define them.

**What this does not establish:** whether any model picks the right tool, how a real agent framework handles tool calls, or how an MCP server behaves.

## Rules

- Only `add` and `multiply` are allowed. Any other tool name returns `unknown_tool`.
- `args` must have exactly the keys `a` and `b`. Otherwise the call returns `bad_args`.
- `a` and `b` must be numbers. Strings and booleans return `bad_args`.
- A failed call runs no tool. Each request runs at most one tool.

## Results

- `add(2, 3)` returns `{'ok': True, 'result': 5}`
- `multiply(2, 3)` returns `{'ok': True, 'result': 6}`
- Unknown tool and string argument return structured errors

## Three controlled configurations

The metric is the count of correct results and structured errors for a fixed pattern of requests: every other request is valid, and the rest are invalid (a string argument).

| Batch size | Correct | Structured errors |
|---|---|---|
| 1 | 1 | 0 |
| 10 | 5 | 5 |
| 100 | 50 | 50 |

The trade-off is only in the counts: the fixed pattern gives half valid and half invalid at every size, so the proportions stay the same. The counts say nothing about how any model or agent performs.

## Run

```bash
python3 17-ai-agents/applied-labs/r40-t009/example.py
```

Expected output:

```
{'ok': True, 'result': 5}
{'ok': True, 'result': 6}
```

## Check

```bash
python3 -m unittest discover -s 17-ai-agents/applied-labs/r40-t009 -p "test_*.py"
```

Expected: `Ran 10 tests` and `OK`, exit code 0.
