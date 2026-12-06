import unittest

from example import DOCUMENTS, search, trace


class TestSearchFixture(unittest.TestCase):
    def test_red_apple_ranks_a_before_b(self):
        self.assertEqual(search("red apple"), ["A", "B"])

    def test_ocean_returns_no_match(self):
        self.assertEqual(search("ocean"), [])

    def test_lowercasing_matches_mixed_case_query(self):
        self.assertEqual(search("RED Apple"), ["A", "B"])

    def test_empty_query_raises(self):
        with self.assertRaises(ValueError):
            search("")


class TestTraceInvariant(unittest.TestCase):
    def test_trace_final_equals_search_output(self):
        for query in ["red apple", "ocean", "apple", "blue sky"]:
            with self.subTest(query=query):
                self.assertEqual(trace(query)["final"], search(query))

    def test_final_is_sorted_subset_of_kept(self):
        for query in ["red apple", "apple", "blue sky"]:
            with self.subTest(query=query):
                state = trace(query)
                self.assertEqual(set(state["final"]), set(state["kept"]))
                self.assertEqual(
                    state["final"],
                    sorted(state["kept"], key=lambda d: (-state["scores"][d], d)),
                )

    def test_every_kept_document_has_positive_score(self):
        state = trace("red apple")
        for doc_id in state["kept"]:
            self.assertGreater(state["scores"][doc_id], 0)

    def test_zero_score_document_is_not_kept(self):
        state = trace("red apple")
        self.assertNotIn("C", state["kept"])


if __name__ == "__main__":
    unittest.main()
