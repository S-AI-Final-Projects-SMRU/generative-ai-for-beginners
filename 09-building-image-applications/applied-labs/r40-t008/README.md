# R40-T008: tensor-shape contract with failure and recovery (preprocessing)

A lab simulation of input checking before an image pipeline. It validates a synthetic batch of N images, each H rows of W pixels, requires pixel values from 0 to 255, and scales them to 0 to 1 without changing the batch shape. It verifies preprocessing only, not model quality.

**Simulation only.** Batches are nested Python lists, not image files. No image library, model, API, or network call is used. The shape and 0..255 rules are this example's own; the lesson does not define them.

**What this does not establish:** whether any image model produces good output for the batch, how a real image library decodes files, or how a real service handles invalid images.

## Rules

- A batch must be a non-empty list of images, each with H rows of W pixels. All images must share one height and one width.
- Every pixel must be a number from 0 to 255. Negative pixels, pixels above 255, and non-numeric pixels are rejected.
- A rejected batch raises `BatchError`. The whole batch is rejected, so the shape never changes silently.
- Valid pixels are scaled: 0 maps to 0.0, 255 maps to 1.0.

## Failure and recovery

Send an invalid batch, such as `[[[300, 0], [0, 0]]]`. `normalize` raises `BatchError` because 300 is above 255. The caller catches the error, and the next valid batch, `[[[0, 255], [128, 64]]]`, succeeds with shape (1, 2, 2). The failed call leaves no partial state behind.

## Fixture

- Valid example: `[[[0, 255], [128, 64]]]`, shape (1, 2, 2)
- Invalid: `[[[-1, 0]]]`, `[[[256, 0]]]`, `[[["red", 0]]]`, and ragged rows such as `[[[0, 1], [2]]]`

## Run

```bash
python3 09-building-image-applications/applied-labs/r40-t008/example.py
```

Expected output:

```
(1, 2, 2)
[[[0.0, 1.0], [0.5019607843137255, 0.25098039215686274]]]
```

## Check

```bash
python3 -m unittest discover -s 09-building-image-applications/applied-labs/r40-t008 -p "test_*.py"
```

Expected: `Ran 9 tests` and `OK`, exit code 0.

