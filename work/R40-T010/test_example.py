import unittest

from example import BOUNDARY, CUSTOM, GATHER, MISSING, NORMAL, PREBUILT, decide


class TestDecisionTable(unittest.TestCase):
    def test_normal_scenario_decision(self):
        self.assertEqual(decide(NORMAL), PREBUILT)

    def test_boundary_scenario_decision(self):
        self.assertEqual(decide(BOUNDARY), CUSTOM)

    def test_missing_information_decision(self):
        self.assertEqual(decide(MISSING), GATHER)


class TestAppliedQuestions(unittest.TestCase):
    def test_q1_predict_output(self):
        """Q1: For the normal facts, what does decide return?

        Answer: use_prebuilt_invoice_model. The format is standard and no
        custom fields are needed, and the lesson lists Invoice Processing as
        a prebuilt model.
        """
        self.assertEqual(decide(NORMAL), "use_prebuilt_invoice_model")

    def test_q2_diagnose_failure(self):
        """Q2: Why does the missing-information case return gather_missing_facts?

        Answer: volume_known is None, so the rule stops before guessing. The
        check verifies a missing fact is never silently treated as True or False.
        """
        self.assertEqual(decide(MISSING), GATHER)
        guessed = dict(MISSING, needs_custom_fields=False)
        self.assertEqual(decide(guessed), PREBUILT)

    def test_q3_boundary_policy(self):
        """Q3: A standard format but custom fields needed. Prebuilt or custom?

        Answer: custom. Any custom-field need moves the decision away from the
        prebuilt model, even when the format is standard. The check verifies it.
        """
        self.assertEqual(decide(BOUNDARY), CUSTOM)


if __name__ == "__main__":
    unittest.main()
