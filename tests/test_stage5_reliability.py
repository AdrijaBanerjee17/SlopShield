"""Stage 5 reliability, security, and edge-case tests.

Covers empty/whitespace/long/Unicode/multiline input, graceful error
handling, explainability integrity, AI-score-as-uncertainty semantics,
and preservation of the existing saved model artifacts.

No model retraining; uses the existing saved artefacts only.
"""

import unittest

from ml.explainability import explain_text
from ml.predict import load_artifacts, predict, reliability_flags, predict_batch
from ml.slop_analyzer import analyze_slop


class TestReliabilityEdgeCases(unittest.TestCase):
    """Edge cases that must never crash the Streamlit application."""

    def test_empty_input_predict_raises(self):
        with self.assertRaises(ValueError):
            predict("")

    def test_whitespace_only_predict_raises(self):
        with self.assertRaises(ValueError):
            predict("   \n\t   ")

    def test_empty_input_reliability_flag(self):
        flags = reliability_flags("")
        self.assertFalse(flags["reliable"])
        self.assertIn("empty", flags["flags"])

    def test_whitespace_reliability_flag(self):
        flags = reliability_flags("   \n   ")
        self.assertFalse(flags["reliable"])
        self.assertIn("empty", flags["flags"])

    def test_short_text_reliability_flag(self):
        flags = reliability_flags("Hi.")
        self.assertFalse(flags["reliable"])
        self.assertIn("short_text", flags["flags"])

    def test_long_text_reliability_flag(self):
        long_text = "word " * 600
        flags = reliability_flags(long_text)
        self.assertIn("long_text", flags["flags"])

    def test_high_filler_reliability_flag(self):
        filler = ("very really quite basically essentially literally just simply " * 20)
        flags = reliability_flags(filler)
        self.assertIn("high_filler", flags["flags"])

    def test_normal_text_reliable(self):
        text = "The patient should take the medication with food twice daily."
        flags = reliability_flags(text)
        self.assertTrue(flags["reliable"])
        self.assertEqual(flags["flags"], [])

    def test_predict_batch_handles_empty_entries(self):
        results = predict_batch(["hello world", "", "   ", "another text sample"])
        self.assertEqual(len(results), 4)
        self.assertIsNotNone(results[0])
        self.assertIsNone(results[1])
        self.assertIsNone(results[2])
        self.assertIsNotNone(results[3])


class TestPredictionExplainabilityIntegrity(unittest.TestCase):
    """Predictions and explanations must reflect real input and the saved model."""

    def test_ai_score_in_bounds(self):
        samples = [
            "The quick brown fox jumps over the lazy dog.",
            "In conclusion, it is important to note that numerous studies have shown significance.",
            "Patient should discontinue medication and contact physician if chest pain occurs.",
            "The cat sat on the mat. The dog ran in the park.",
        ]
        for text in samples:
            p = predict(text)
            self.assertGreaterEqual(p.ai_score, 0.0, msg=text)
            self.assertLessEqual(p.ai_score, 1.0, msg=text)
            self.assertGreaterEqual(p.confidence, 0.0)
            self.assertLessEqual(p.confidence, 1.0)
            self.assertIn(p.label, (0, 1))

    def test_explain_returns_real_features(self):
        text = "In conclusion, it is important to note that the system is efficient."
        e = explain_text(text)
        self.assertIn(e.prediction, (0, 1))
        self.assertGreaterEqual(e.ai_score, 0.0)
        self.assertLessEqual(e.ai_score, 1.0)
        if e.prediction == 1:
            self.assertGreaterEqual(e.ai_score, 0.5)
        else:
            self.assertLess(e.ai_score, 0.5)

    def test_explain_unicode_text(self):
        text = "The café résumé shows naïve coöperation. ¿Cómo está usted?"
        e = explain_text(text)
        self.assertIn(e.prediction, (0, 1))
        self.assertGreaterEqual(e.ai_score, 0.0)
        self.assertLessEqual(e.ai_score, 1.0)

    def test_explain_multiline_text(self):
        text = "First line.\nSecond line.\nThird line with more content here."
        e = explain_text(text)
        self.assertIn(e.prediction, (0, 1))
        self.assertGreaterEqual(e.ai_score, 0.0)
        self.assertLessEqual(e.ai_score, 1.0)

    def test_explain_long_text(self):
        text = "This is a sentence with some content. " * 50
        e = explain_text(text)
        self.assertIn(e.prediction, (0, 1))
        self.assertGreaterEqual(e.ai_score, 0.0)
        self.assertLessEqual(e.ai_score, 1.0)

    def test_explain_empty_input_raises(self):
        with self.assertRaises(ValueError):
            explain_text("")
        with self.assertRaises(ValueError):
            explain_text("   ")

    def test_slop_analyzer_unicode(self):
        text = "The café has excellent croissants. In conclusion, the café is great."
        r = analyze_slop(text)
        self.assertGreaterEqual(r.overall_score, 0.0)
        self.assertLessEqual(r.overall_score, 100.0)

    def test_slop_analyzer_empty(self):
        r = analyze_slop("")
        self.assertEqual(r.overall_score, 0.0)

    def test_slop_analyzer_whitespace_only(self):
        r = analyze_slop("   \n   ")
        self.assertEqual(r.overall_score, 0.0)

    def test_ai_score_field_not_probability(self):
        p = predict("The quick brown fox jumps over the lazy dog.")
        self.assertTrue(hasattr(p, "ai_score"))
        self.assertFalse(hasattr(p, "ai_probability"))


class TestModelArtifactsPreserved(unittest.TestCase):
    """Existing model artifacts must remain loadable and unchanged in behavior."""

    def test_vectorizer_and_model_load(self):
        vectorizer, model = load_artifacts()
        self.assertIsNotNone(vectorizer)
        self.assertIsNotNone(model)

    def test_model_has_no_predict_proba(self):
        _, model = load_artifacts()
        self.assertFalse(hasattr(model, "predict_proba"))

    def test_model_has_decision_function(self):
        _, model = load_artifacts()
        self.assertTrue(hasattr(model, "decision_function"))

    def test_model_is_linear_svc(self):
        _, model = load_artifacts()
        self.assertEqual(type(model).__name__, "LinearSVC")


if __name__ == "__main__":
    unittest.main()

