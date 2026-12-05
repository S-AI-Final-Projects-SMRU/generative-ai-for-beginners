# R40-T003: decision table for choosing an AI Builder approach

A lab simulation. It maps three input scenarios to one decision each, with a rationale tied to the lesson. A second, plain calculation checks the first one on the same inputs.

**Simulation only.** No Power Platform, AI Builder, Dataverse, Power Automate, or network call is used. The rule is a simplified reading of the lesson, not a complete method for choosing an approach in a real project. It makes no claim about how accurate any AI Builder model is.

## Scenarios and expected decisions

| Scenario | Input facts | Expected decision | Rationale (from the lesson) |
|---|---|---|---|
| normal | standard format, no custom fields, volume known | `use_prebuilt_invoice_model` | The lesson lists Invoice Processing as a prebuilt model, so no data gathering or training is needed. |
| boundary | non-standard format, custom fields needed, volume known | `use_custom_ai_builder_model` | The lesson says custom models are possible, but with limits to check first. |
| missing information | standard format, custom fields unknown, volume known | `gather_missing_facts` | The lesson stresses describing requirements clearly before building. |

The boundary decision is: a standard format **and** no custom fields is what qualifies for the prebuilt model. Any custom-field need, even with a standard format, moves the decision to a custom model.

## Files

- `example.py`: the `decide` function and its decision constants
- `test_example.py`: the decision table, a second independent calculation, and boundary and invalid-input checks

## Run

```bash
python3 10-building-low-code-ai-applications/applied-labs/r40-t003/example.py
```

Expected output: `use_prebuilt_invoice_model`

## Check

```bash
python3 -m unittest discover -s 10-building-low-code-ai-applications/applied-labs/r40-t003 -p "test_*.py"
```

Expected: `Ran 5 tests` and `OK`, exit code 0.
