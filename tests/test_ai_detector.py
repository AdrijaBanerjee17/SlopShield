"""Automated tests for the Stage 2 AI-authorship detector (ml/predict.py).

Uses the saved joblib artifacts (vectorizer + best model). Covers loading,
normal/long-text inference, empty-input handling, and confidence bounds.
"""

import unittest

from ml.predict import load_artifacts, predict, preprocess_text

SHORT_HUMAN = "The quick brown fox jumps over the lazy dog."
LONG_TEXT = (
    "In conclusion, it is important to note that numerous studies have shown "
    "that the aforementioned topic is of significant relevance in today's "
    "contemporary society. Furthermore, additionally, moreover, it is crucial "
    "to highlight that various researchers have indicated that this matter "
    "deserves further attention and careful consideration."
)


class TestAIDetector(unittest.TestCase):
    def test_artifacts_load(self):
        vectorizer, model = load_artifacts()
        self.assertIsNotNone(vectorizer)
        self.assertIsNotNone(model)

    def test_preprocess_text_normalises_whitespace(self):
        self.assertEqual(preprocess_text("  hello   world  "), "hello world")
        self.assertEqual(preprocess_text(""), "")
        self.assertEqual(preprocess_text(None), "")

    def test_prediction_bounds_and_fields(self):
        p = predict(SHORT_HUMAN)
        self.assertIn(p.label, (0, 1))
        self.assertIn(p.label_name, ("human-written", "AI-generated"))
        self.assertGreaterEqual(p.confidence, 0.0)
        self.assertLessEqual(p.confidence, 1.0)
        self.assertGreaterEqual(p.ai_probability, 0.0)
        self.assertLessEqual(p.ai_probability, 1.0)
        self.assertEqual(p.model, "LinearSVC")

    def test_long_text_prediction(self):
        p = predict(LONG_TEXT)
        self.assertIn(p.label, (0, 1))
        self.assertGreaterEqual(p.confidence, 0.0)
        self.assertLessEqual(p.confidence, 1.0)

    def test_empty_input_raises(self):
        with self.assertRaises(ValueError):
            predict("")
        with self.assertRaises(ValueError):
            predict("   ")


if __name__ == "__main__":
    unittest.main()
