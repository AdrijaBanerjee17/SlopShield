"""Automated tests for the Stage 3 slop analyzer (ml/slop_analyzer.py).

Covers: empty/short text, repetitive text, diverse/high-quality text,
score bounds, indicator structure, sentence insights, and the
AI-vs-quality separation principle.
"""

import unittest

from ml.slop_analyzer import analyze_slop, score_to_level

REPETITIVE = (
    "In conclusion, it is important to note that the system is efficient. "
    "Furthermore, it is worth noting that the system is efficient. "
    "In addition, the system is efficient and it is crucial to note that. "
    "The system is efficient, moreover, and additionally it works well."
)

DIVERSE = (
    "The quick brown fox jumps over the lazy dog. "
    "Bright sunlight filtered through the canopy. "
    "She whispered a secret to the old oak tree. "
    "Mountains rise where the ocean once slept."
)


class TestSlopAnalyzer(unittest.TestCase):
    def test_empty_text_scores_zero(self):
        r = analyze_slop("")
        self.assertEqual(r.overall_score, 0.0)
        self.assertEqual(len(r.indicators), 4)
        self.assertEqual(r.stats["words"], 0)

    def test_whitespace_only_scores_zero(self):
        r = analyze_slop("   \n   ")
        self.assertEqual(r.overall_score, 0.0)

    def test_score_in_bounds(self):
        for text in ["", REPETITIVE, DIVERSE, "x"]:
            r = analyze_slop(text)
            self.assertGreaterEqual(r.overall_score, 0.0)
            self.assertLessEqual(r.overall_score, 100.0)
            for ind in r.indicators:
                self.assertGreaterEqual(ind.score, 0.0)
                self.assertLessEqual(ind.score, 100.0)
                self.assertIn(ind.level, ("Low", "Moderate", "High"))

    def test_repetitive_text_scores_higher_than_diverse(self):
        rep = analyze_slop(REPETITIVE)
        div = analyze_slop(DIVERSE)
        self.assertGreater(rep.overall_score, div.overall_score)

    def test_indicator_structure(self):
        r = analyze_slop(REPETITIVE)
        names = {ind.name for ind in r.indicators}
        self.assertEqual(
            names,
            {
                "Repetitive Phrasing",
                "Generic Filler Density",
                "Structural Uniformity",
                "Voice Originality",
            },
        )
        for ind in r.indicators:
            self.assertIsInstance(ind.score, float)
            self.assertIsInstance(ind.detail, str)
            self.assertIsInstance(ind.suggestion, str)

    def test_sentence_insights_flag_generic_phrases(self):
        r = analyze_slop("In conclusion, the result is clear. Moreover, it works.")
        joined = " ".join(" ".join(i["reasons"]) for i in r.sentence_insights)
        self.assertIn("generic phrase", joined)

    def test_stats_present(self):
        r = analyze_slop(DIVERSE)
        s = r.stats
        self.assertIn("words", s)
        self.assertIn("sentences", s)
        self.assertIn("avg_sentence_length", s)
        self.assertIn("vocab_diversity_ttr", s)

    def test_score_to_level(self):
        self.assertEqual(score_to_level(10), "Low")
        self.assertEqual(score_to_level(45), "Moderate")
        self.assertEqual(score_to_level(80), "High")


if __name__ == "__main__":
    unittest.main()
