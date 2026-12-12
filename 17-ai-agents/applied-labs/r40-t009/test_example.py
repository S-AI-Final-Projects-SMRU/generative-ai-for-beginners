import unittest

from example import ALLOWED_TOOLS, dispatch


class TestResults(unittest.TestCase):
    def test_add_two_and_three_is_five(self):
        self.assertEqual(dispatch({"tool": "add", "args": {"a": 2, "b": 3}}), {"ok": True, "result": 5})

    def test_multiply_two_and_three_is_six(self):
        self.assertEqual(dispatch({"tool": "multiply", "args": {"a": 2, "b": 3}}), {"ok": True, "result": 6})


class TestStructuredErrors(unittest.TestCase):
    def test_unknown_tool_is_structured_error(self):
        result = dispatch({"tool": "delete_all", "args": {"a": 1, "b": 2}})
        self.assertFalse(result["ok"])
        self.assertEqual(result["error"]["code"], "unknown_tool")

    def test_string_argument_is_structured_error(self):
        result = dispatch({"tool": "add", "args": {"a": "2", "b": 3}})
        self.assertFalse(result["ok"])
        self.assertEqual(result["error"]["code"], "bad_args")

    def test_bool_is_not_a_number(self):
        result = dispatch({"tool": "add", "args": {"a": True, "b": 3}})
        self.assertEqual(result["error"]["code"], "bad_args")

    def test_missing_args_is_structured_error(self):
        result = dispatch({"tool": "add"})
        self.assertEqual(result["error"]["code"], "bad_args")


class TestFailedCallRunsNothing(unittest.TestCase):
    def test_failed_call_does_not_run_the_tool(self):
        calls = []
        original = dict(ALLOWED_TOOLS)
        ALLOWED_TOOLS["add"] = lambda a, b: calls.append((a, b)) or a + b
        try:
            dispatch({"tool": "add", "args": {"a": "2", "b": 3}})
            self.assertEqual(calls, [])
        finally:
            ALLOWED_TOOLS.clear()
            ALLOWED_TOOLS.update(original)


class TestConfigurationComparison(unittest.TestCase):
    """Three controlled batch sizes, a fixed valid/invalid pattern.

    Metric: correct results and structured errors for each batch size.
    This is a fixture count, not a measure of any model.
    """

    VALID = {"tool": "add", "args": {"a": 2, "b": 3}}
    INVALID = {"tool": "add", "args": {"a": "2", "b": 3}}

    def run_batch(self, size):
        requests = [self.VALID if i % 2 == 0 else self.INVALID for i in range(size)]
        results = [dispatch(r) for r in requests]
        correct = sum(1 for r in results if r["ok"])
        errors = sum(1 for r in results if not r["ok"])
        return correct, errors

    def test_batch_of_one(self):
        self.assertEqual(self.run_batch(1), (1, 0))

    def test_batch_of_ten(self):
        self.assertEqual(self.run_batch(10), (5, 5))

    def test_batch_of_one_hundred(self):
        self.assertEqual(self.run_batch(100), (50, 50))


if __name__ == "__main__":
    unittest.main()
