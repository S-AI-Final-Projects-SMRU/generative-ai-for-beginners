import unittest

from example import DOCUMENTS, search


class TestNormalSearch(unittest.TestCase):
    def test_red_apple_ranks_a_before_b(self):
        self.assertEqual(search("red apple"), ["A", "B"])

    def test_results_are_document_ids(self):
        result = search("red apple")
        self.assertTrue(all(isinstance(doc_id, str) for doc_id in result))


class TestBoundaryCases(unittest.TestCase):
    def test_no_shared_words_returns_empty_list(self):
        self.assertEqual(search("ocean"), [])

    def test_document_with_zero_overlap_is_excluded(self):
        self.assertNotIn("C", search("red apple"))

    def test_lowercasing_matches_mixed_case_query(self):
        self.assertEqual(search("RED Apple"), ["A", "B"])

    def test_tie_is_broken_by_document_id(self):
        docs = {"B": "apple", "A": "apple"}
        self.assertEqual(search("apple", docs), ["A", "B"])


class TestInvalidInput(unittest.TestCase):
    def test_empty_query_raises(self):
        with self.assertRaises(ValueError):
            search("")

    def test_whitespace_query_raises(self):
        with self.assertRaises(ValueError):
            search("   ")

    def test_non_string_query_raises(self):
        with self.assertRaises(ValueError):
            search(None)


if __name__ == "__main__":
    unittest.main()
