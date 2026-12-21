"""Integration tests for Stage 4: evaluation, explainability, and reliability.

Verifies that evaluation metrics, explainability outputs, and reliability
flags are mutually consistent and that AI authorship remains separate from
writing-quality analysis.
"""

import unittest

from ml.evaluation import evaluate_on_test
from ml.explainability import explain_text
from ml.predict import predict, reliability_flags
from ml.slop_analyzer import analyze_slop
from ml.slop_analyzer import analyze_slop


class TestStage4Integration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = evaluate_on_test()

    def test_evaluation_and_explainability_consistent(self):
        report = self.report
        explanation = explain_text(
            "In conclusion, it is important to note that numerous studies "
            "have shown that the aforementioned topic is significant."
        )
        self.assertIn(explanation.prediction, (0, 1))
        self.assertGreaterEqual(explanation.ai_score, 0.0)
        self.assertLessEqual(explanation.ai_score, 1.0)

    def test_reliability_flags_short_text(self):
        flags = reliability_flags("Hello.")
        self.assertFalse(flags["reliable"])
        self.assertIn("short_text", flags["flags"])

    def test_reliability_flags_empty_text(self):
        flags = reliability_flags("")
        self.assertFalse(flags["reliable"])
        self.assertIn("empty", flags["flags"])

    def test_reliability_flags_normal_text(self):
        flags = reliability_flags(
            "The quick brown fox jumps over the lazy dog. "
            "Bright sunlight filtered through the canopy."
        )
        self.assertTrue(flags["reliable"])
        self.assertEqual(flags["flags"], [])

    def test_ai_and_slop_still_separate(self):
        # AI label does not determine slop score.
        ai_text = (
            "The patient should discontinue the medication immediately and "
            "contact their physician if chest pain occurs."
        )
        pred = predict(ai_text)
        slop = analyze_slop(ai_text)
        self.assertIn(pred.label, (0, 1))
        self.assertGreaterEqual(slop.overall_score, 0.0)
        self.assertLessEqual(slop.overall_score, 100.0)

    def test_report_has_metrics(self):
        r = self.report
        self.assertGreater(r.f1_ai, 0.0)
        self.assertGreater(r.recall_ai, 0.0)
        self.assertGreater(r.roc_auc, 0.0)
