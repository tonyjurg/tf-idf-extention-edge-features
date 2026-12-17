import unittest

from scripts.build_levenshtein_tfidf_edges import (
    Verse,
    build_edges,
    edit_similarity,
    levenshtein_distance,
)


class LevenshteinTfidfTests(unittest.TestCase):
    def test_token_edits_and_normalization(self):
        source = ("a", "b", "c", "d")
        self.assertEqual(levenshtein_distance(source, source), 0)
        self.assertEqual(levenshtein_distance(source, ("a", "x", "c", "d")), 1)
        self.assertEqual(levenshtein_distance(source, ("a", "b", "c")), 1)
        self.assertAlmostEqual(edit_similarity(source, ("a", "x", "c", "d")), 0.75)

    def test_order_changes_ranking_when_vocabulary_is_identical(self):
        weights = {"a": 0.5, "b": 0.5, "c": 0.5, "d": 0.5}
        records = [
            Verse(10, ("a", "b", "c", "d"), weights),
            Verse(20, ("a", "b", "c", "d"), weights),
            Verse(30, ("d", "c", "b", "a"), weights),
            Verse(40, ("w", "x", "y", "z"), {"w": 0.5, "x": 0.5, "y": 0.5, "z": 0.5}),
        ]
        edges, stats = build_edges(
            records, max_posting=10, candidate_k=10, top_k=2,
            min_cosine=0, min_edit=0, min_score=0,
        )
        self.assertEqual(next(iter(edges[10])), 20)
        self.assertGreater(edges[10][20], edges[10][30])
        self.assertNotIn(10, edges[10])
        self.assertNotIn(40, edges[10])
        self.assertEqual(stats["verses"], 4)


if __name__ == "__main__":
    unittest.main()
