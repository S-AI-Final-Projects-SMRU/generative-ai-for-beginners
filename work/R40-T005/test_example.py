import unittest

from example import ConfigError, LocalAdapter, validate, validate_and_launch


VALID = {"command": "python", "args": ["server.py"], "env": {"API_KEY": "secret-value"}}


class TestRules(unittest.TestCase):
    def test_missing_command_fails(self):
        with self.assertRaises(ConfigError):
            validate({"args": ["server.py"]})

    def test_blank_command_fails(self):
        with self.assertRaises(ConfigError):
            validate({"command": "   ", "args": []})

    def test_single_string_args_fails(self):
        with self.assertRaises(ConfigError):
            validate({"command": "python", "args": "server.py"})

    def test_valid_record_produces_summary(self):
        summary = validate(VALID)
        self.assertEqual(summary["command"], "python")
        self.assertEqual(summary["args"], ["server.py"])


class TestRedaction(unittest.TestCase):
    def test_env_values_are_redacted(self):
        summary = validate(VALID)
        self.assertEqual(summary["env"], {"API_KEY": "<redacted>"})

    def test_secret_value_absent_from_summary(self):
        self.assertNotIn("secret-value", str(validate(VALID)))


class TestNoLaunch(unittest.TestCase):
    def test_valid_record_is_recorded_not_launched(self):
        adapter = LocalAdapter()
        result = validate_and_launch(VALID, adapter)
        self.assertEqual(result, "recorded, not launched")
        self.assertEqual(len(adapter.launch_calls), 1)

    def test_invalid_record_never_reaches_adapter(self):
        adapter = LocalAdapter()
        with self.assertRaises(ConfigError):
            validate_and_launch({"args": ["server.py"]}, adapter)
        self.assertEqual(adapter.launch_calls, [])


if __name__ == "__main__":
    unittest.main()
