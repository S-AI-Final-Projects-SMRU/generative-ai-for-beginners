"""Validate and normalize a small synthetic image batch.

Lab simulation only. Batches are nested Python lists, not real image files.
No model, image library, or network call is used. This checks preprocessing
only; it says nothing about model quality.
"""


class BatchError(ValueError):
    """Raised when a batch has the wrong structure or an out-of-range pixel."""


def batch_shape(batch):
    """Return (N, H, W) for a batch of N images, each H rows of W pixels."""
    if not isinstance(batch, list) or not batch:
        raise BatchError("batch must be a non-empty list")
    height_list = []
    width_set = set()
    for image in batch:
        if not isinstance(image, list) or not image:
            raise BatchError("each image must be a non-empty list of rows")
        widths = set()
        for row in image:
            if not isinstance(row, list) or not row:
                raise BatchError("each row must be a non-empty list of pixels")
            widths.add(len(row))
        if len(widths) != 1:
            raise BatchError("all rows in an image must have the same width")
        width_set.add(widths.pop())
        height_list.append(len(image))
    if len(set(height_list)) != 1 or len(width_set) != 1:
        raise BatchError("all images in a batch must have the same height and width")
    return (len(batch), height_list[0], width_set.pop())


def normalize(batch):
    """Scale pixels from 0..255 to 0..1, keeping the batch shape.

    Raises BatchError if any pixel is not a number or is outside 0..255.
    The batch is rejected as a whole, so the shape never changes silently.
    """
    shape = batch_shape(batch)
    out = []
    for image in batch:
        out_image = []
        for row in image:
            out_row = []
            for pixel in row:
                if isinstance(pixel, bool) or not isinstance(pixel, (int, float)):
                    raise BatchError(f"pixel is not a number: {pixel!r}")
                if pixel < 0 or pixel > 255:
                    raise BatchError(f"pixel out of range 0..255: {pixel}")
                out_row.append(pixel / 255)
            out_image.append(out_row)
        out.append(out_image)
    return out, shape


if __name__ == "__main__":
    normalized, shape = normalize([[[0, 255], [128, 64]]])
    print(shape)
    print(normalized)
