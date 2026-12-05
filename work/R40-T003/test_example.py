import unittest

from example import GATHER, CUSTOM, PREBUILT, decide

# Explicit expected-result table: the published decision table.
# Each row is (scenario name, input facts, expected decision).
DECISION_TABLE = [
    (
        "normal",
        {"has_standard_format": True, "needs_custom_fields": False, "volume_known": True},
        PREBUILT,
    ),
    (
        "boundary",
        {"has_standard_format": False, "needs_custom_fields": True, "volume_known": True},
        CUSTOM,
    ),
    (
        "missing_information",
        {"has_standard_format": True, "needs_custom_fields": None, "volume_known": True},
        GATHER,
    ),
]


def simple_independent_decision(facts):
    """A second, deliberately plain calculation of the same rule, for comparison."""
    if any(facts.get(k) is None for k in ("has_standard_format", "needs_custom_fields", "volume_known")):
        return GATHER
    if facts["has_standard_format"] and not facts["needs_custom_fields"]:
        return PREBUILT
    return CUSTOM


class TestDecisionTable(unittest.TestCase):
    def test_each_scenario_matches_published_decision(self):
        for name, facts, expected in DECISION_TABLE:
            with self.subTest(scenario=name):
                self.assertEqual(decide(facts), expected)

    def test_direct_and_independent_calculations_agree(self):
        for name, facts, _ in DECISION_TABLE:
            with self.subTest(scenario=name):
                self.assertEqual(decide(facts), simple_independent_decision(facts))


class TestBoundaryDecision(unittest.TestCase):
    def test_standard_format_but_custom_fields_needed_is_custom(self):
        facts = {"has_standard_format": True, "needs_custom_fields": True, "volume_known": True}
        self.assertEqual(decide(facts), CUSTOM)

    def test_missing_volume_gathers_facts_even_if_other_facts_are_clear(self):
        facts = {"has_standard_format": True, "needs_custom_fields": False, "volume_known": None}
        self.assertEqual(decide(facts), GATHER)


class TestInvalidInput(unittest.TestCase):
    def test_non_dict_input_raises(self):
        with self.assertRaises(ValueError):
            decide(None)


if __name__ == "__main__":
    unittest.main()
