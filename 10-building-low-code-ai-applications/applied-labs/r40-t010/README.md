# R40-T010: scenario assessment (decision rule with applied questions)

A lab simulation of choosing an AI Builder approach. It applies a decision rule to three input scenarios and answers three applied questions, each with a rationale and an executable check.

**Simulation only.** No Power Platform, AI Builder, Dataverse, or network call is used. The rule is a simplified reading of the lesson, not a complete method for choosing an approach. The model's accuracy is not claimed.

**What this does not establish:** whether the prebuilt Invoice Processing model extracts a given invoice correctly, or how a custom model would perform.

## Decision table

| Scenario | Input facts | Expected decision | Rationale (from the lesson) |
|---|---|---|---|
| normal | standard format, no custom fields, volume known | `use_prebuilt_invoice_model` | The lesson lists Invoice Processing as a prebuilt model, so no data gathering or training is needed. |
| boundary | standard format, custom fields needed, volume known | `use_custom_ai_builder_model` | The lesson says custom models are possible, but with limits to check first. |
| missing information | standard format, custom fields unknown, volume known | `gather_missing_facts` | The lesson stresses describing requirements clearly before building. |

## Applied questions

**Q1. Predict an output.** For the normal facts, what does `decide` return?
Answer: `use_prebuilt_invoice_model`. The format is standard and no custom fields are needed.
Check: `test_q1_predict_output`

**Q2. Diagnose a failure.** Why does the missing-information case return `gather_missing_facts`?
Answer: needs_custom_fields is None, so the rule stops before guessing. Treating it as False would wrongly return the prebuilt model. volume_known is also a required fact: a missing volume must stop the rule too.
Check: `test_q2_diagnose_failure`

**Q3. Choose a boundary policy.** A standard format with custom fields needed: prebuilt or custom?
Answer: custom. Any custom-field need moves the decision away from the prebuilt model, even when the format is standard.
Check: `test_q3_boundary_policy`

## Run

```bash
python3 10-building-low-code-ai-applications/applied-labs/r40-t010/example.py
```

Expected output: `use_prebuilt_invoice_model`

## Check

```bash
python3 -m unittest discover -s 10-building-low-code-ai-applications/applied-labs/r40-t010 -p "test_*.py"
```

Expected: `Ran 6 tests` and `OK`, exit code 0.
