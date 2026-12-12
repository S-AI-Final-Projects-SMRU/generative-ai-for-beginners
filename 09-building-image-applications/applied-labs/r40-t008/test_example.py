import unittest

from example import BatchError, batch_shape, normalize


VALID = [[[0, 255], [128, 64]]]


class TestShapeAndNormalize(unittest.TestCase):
    def test_example_batch_keeps_shape(self):
        normalized, shape = normalize(VALID)
        self.assertEqual(shape, (1, 2, 2))
        self.assertEqual(batch_shape(normalized), (1, 2, 2))

    def test_zero_maps_to_zero(self):
        normalized, _ = normalize([[[0]]])
        self.assertEqual(normalized, [[[0.0]]])

    def test_255_maps_to_one(self):
        normalized, _ = normalize([[[255]]])
        self.assertEqual(normalized, [[[1.0]]])

    def test_middle_value_scales_linearly(self):
        normalized, _ = normalize([[[128]]])
        self.assertAlmostEqual(normalized[0][0][0], 128 / 255)


class TestInvalidPixels(unittest.TestCase):
    def test_negative_pixel_is_rejected(self):
        with self.assertRaises(BatchError):
            normalize([[[-1, 0]]])

    def test_pixel_above_255_is_rejected(self):
        with self.assertRaises(BatchError):
            normalize([[[256, 0]]])

    def test_non_number_pixel_is_rejected(self):
        with self.assertRaises(BatchError):
            normalize([[["red", 0]]])

    def test_ragged_rows_are_rejected(self):
        with self.assertRaises(BatchError):
            batch_shape([[[0, 1], [2]]])


class TestFailureThenRecovery(unittest.TestCase):
    def test_next_valid_batch_succeeds_after_a_rejection(self):
        with self.assertRaises(BatchError):
            normalize([[[300, 0], [0, 0]]])
        normalized, shape = normalize(VALID)
        self.assertEqual(shape, (1, 2, 2))
        self.assertEqual(normalized[0][0], [0.0, 1.0])


if __name__ == "__main__":
    unittest.main()
