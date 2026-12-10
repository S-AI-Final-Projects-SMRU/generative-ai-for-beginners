import unittest

from example import DECLARED, TEMPLATE, TemplateError, render


class TestRendering(unittest.TestCase):
    def test_name_and_topic_render_supplied_values(self):
        result = render(TEMPLATE, {"name": "Asha", "topic": "photosynthesis"})
        self.assertEqual(result, "Write a short greeting for Asha about photosynthesis.")

    def test_braces_inside_user_data_stay_literal(self):
        result = render(TEMPLATE, {"name": "{{topic}}", "topic": "rivers"})
        self.assertEqual(result, "Write a short greeting for {{topic}} about rivers.")

    def test_braces_in_topic_stay_literal(self):
        result = render(TEMPLATE, {"name": "Asha", "topic": "{x}"})
        self.assertEqual(result, "Write a short greeting for Asha about {x}.")


class TestValidation(unittest.TestCase):
    def test_missing_topic_fails(self):
        with self.assertRaises(TemplateError):
            render(TEMPLATE, {"name": "Asha"})

    def test_unknown_key_fails(self):
        with self.assertRaises(TemplateError):
            render(TEMPLATE, {"name": "Asha", "topic": "rivers", "role": "teacher"})

    def test_non_dict_values_fail(self):
        with self.assertRaises(TemplateError):
            render(TEMPLATE, ["Asha", "rivers"])


class TestWorkedExampleRegression(unittest.TestCase):
    """Runs the exact input-to-output example that the README publishes."""

    def test_worked_example_output_matches_readme(self):
        result = render(TEMPLATE, {"name": "Asha", "topic": "photosynthesis"})
        self.assertEqual(result, "Write a short greeting for Asha about photosynthesis.")

    def test_declared_variables_are_name_and_topic(self):
        self.assertEqual(DECLARED, ("name", "topic"))


if __name__ == "__main__":
    unittest.main()
