# R40-T007: template rendering with validation (worked example)

A lab simulation of the template step of prompt building. It fills declared variables into a fixed instruction template, rejects missing and unknown keys, and inserts user values as literal text.

**Simulation only.** No model, API, or network call is used. Rendering a template is not a model call, so this example shows nothing about how any model responds.

**Templating alone does not prevent prompt injection.** Keeping user data separate from the fixed instructions stops user values from changing the template's structure. It does not stop a model from following instructions written inside user text. Treat this as one layer, not a defence.

The lesson writes variables as `{{variable}}`, and this example uses the same syntax. The validation rules (missing and unknown keys fail) are this example's own, not rules stated in the lesson.

## Worked example: input to output

The fixed instruction template:

```
Write a short greeting for {{name}} about {{topic}}.
```

Declared variables: `name`, `topic`.

**Input:**

```python
{"name": "Asha", "topic": "photosynthesis"}
```

**Output:**

```
Write a short greeting for Asha about photosynthesis.
```

**Input with braces in user data:**

```python
{"name": "{{topic}}", "topic": "rivers"}
```

**Output:** the braces stay literal:

```
Write a short greeting for {{topic}} about rivers.
```

**Failing inputs:**

- `{"name": "Asha"}`: fails, because `topic` is missing.
- `{"name": "Asha", "topic": "rivers", "role": "teacher"}`: fails, because `role` is not declared.

## Files

- `example.py`: the renderer and the template
- `test_example.py`: the required cases and a regression test that runs the worked example above

## Run

```bash
python3 05-advanced-prompts/applied-labs/r40-t007/example.py
```

Expected output: `Write a short greeting for Asha about photosynthesis.`

## Check

```bash
python3 -m unittest discover -s 05-advanced-prompts/applied-labs/r40-t007 -p "test_*.py"
```

Expected: `Ran 8 tests` and `OK`, exit code 0.
