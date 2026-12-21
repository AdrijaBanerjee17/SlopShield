"""Automated tests for Stage 4 explainability (ml/explainability.py).

Verifies that feature contributions are extracted from the trained model and
that per-text explanations respect the AI/human direction of coefficients.
"""

import unittest

from ml.explainability import explain_text


class TestExplainability(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.explanation = explain_text(
            "In conclusion, it is important to note that the system is "
            "efficient and works well."
        )

    def test_explanation_fields(self):
        e = self.explanation
        self.assertIn(e.prediction, (0, 1))
        self.assertGreaterEqual(e.ai_score, 0.0)
        self.assertLessEqual(e.ai_score, 1.0)
        self.assertIsInstance(e.top_ai_features, list)
        self.assertIsInstance(e.top_human_features, list)
        self.assertIsInstance(e.global_top_ai, list)
        self.assertIsInstance(e.global_top_human, list)

    def test_ai_feature_contributions_positive(self):
        for f in self.explanation.top_ai_features:
            self.assertGreaterEqual(f.contribution, 0.0)

    def test_human_feature_contributions_negative(self):
        for f in self.explanation.top_human_features:
            self.assertLessEqual(f.contribution, 0.0)

    def test_global_features_structure(self):
        for feature, coef in self.explanation.global_top_ai:
            self.assertGreaterEqual(coef, 0.0)
        for feature, coef in self.explanation.global_top_human:
            self.assertLessEqual(coef, 0.0)

    def test_empty_input_raises(self):
        with self.assertRaises(ValueError):
            explain_text("")
        with self.assertRaises(ValueError):
            explain_text("   ")

    def test_prediction_matches_score(self):
        e = self.explanation
        if e.prediction == 1:
            self.assertGreaterEqual(e.ai_score, 0.5)
        else:
            self.assertLess(e.ai_score, 0.5)


if __name__ == "__main__":
    unittest.main()
