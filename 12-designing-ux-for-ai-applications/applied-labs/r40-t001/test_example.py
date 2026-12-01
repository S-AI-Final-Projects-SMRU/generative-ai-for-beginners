import unittest

from example import ChunkRejected, Message, run_simulation, COMPLETE, ERROR, ERROR_MARKER


class TestNormalStream(unittest.TestCase):
    def test_two_chunks_append_in_order(self):
        result = run_simulation("msg-1", ["Hello, ", "world."])
        self.assertEqual(result.text, "Hello, world.")
        self.assertEqual(result.state, COMPLETE)

    def test_message_id_is_stable(self):
        result = run_simulation("msg-42", ["a", "b"])
        self.assertEqual(result.id, "msg-42")


class TestErrorRecovery(unittest.TestCase):
    def test_error_keeps_received_text_with_marker(self):
        result = run_simulation("msg-2", ["Hello, ", "world.", "more"], fail_after=2)
        self.assertEqual(result.state, ERROR)
        self.assertTrue(result.text.startswith("Hello, world."))
        self.assertIn(ERROR_MARKER, result.text)


class TestRejectedChunks(unittest.TestCase):
    def test_chunk_after_complete_is_rejected(self):
        message = Message("msg-3")
        message.append_chunk("done")
        message.complete()
        with self.assertRaises(ChunkRejected):
            message.append_chunk("late")

    def test_text_unchanged_after_rejection(self):
        message = Message("msg-4")
        message.append_chunk("final")
        message.complete()
        with self.assertRaises(ChunkRejected):
            message.append_chunk(" extra")
        self.assertEqual(message.text, "final")


if __name__ == "__main__":
    unittest.main()
