import unittest

import baseline
import example
from example import ChunkRejected, append_text


class TestContract(unittest.TestCase):
    def test_two_chunks_append_in_order(self):
        result = example.run_simulation("msg-1", ["Hello, ", "world."])
        self.assertEqual(result.text, "Hello, world.")
        self.assertEqual(result.state, example.COMPLETE)

    def test_error_keeps_received_text_with_marker(self):
        result = example.run_simulation("msg-2", ["Hello, ", "world.", "more"], fail_after=2)
        self.assertEqual(result.state, example.ERROR)
        self.assertTrue(result.text.startswith("Hello, world."))
        self.assertIn(example.ERROR_MARKER, result.text)

    def test_chunk_after_complete_is_rejected(self):
        message = example.Message("msg-3")
        message.append_chunk("done")
        message.complete()
        with self.assertRaises(ChunkRejected):
            message.append_chunk("late")


class TestBeforeAfterEquivalence(unittest.TestCase):
    CHUNK_CASES = [
        ["Hello, ", "world."],
        ["Hello, ", "world.", "more"],
        ["a"],
        [],
    ]

    def test_same_text_and_state_on_each_fixture(self):
        for chunks in self.CHUNK_CASES:
            with self.subTest(chunks=chunks):
                before = baseline.run_simulation("m", chunks)
                after = example.run_simulation("m", chunks)
                self.assertEqual(before.text, after.text)
                self.assertEqual(before.state, after.state)

    def test_same_error_handling_on_each_fixture(self):
        for chunks in self.CHUNK_CASES:
            with self.subTest(chunks=chunks):
                before = baseline.run_simulation("m", chunks, fail_after=1)
                after = example.run_simulation("m", chunks, fail_after=1)
                self.assertEqual(before.text, after.text)
                self.assertEqual(before.state, after.state)

    def test_append_text_adds_chunk_in_order(self):
        self.assertEqual(append_text("", "Hello, "), "Hello, ")
        self.assertEqual(append_text("Hello, ", "world."), "Hello, world.")


if __name__ == "__main__":
    unittest.main()
