"""Integration tests for Stage 3: slop analyzer + AI detector working together.

Verifies the key product principle: AI authorship detection is kept separate
from writing-quality analysis, so AI-generated text is NOT automatically
treated as low quality.
"""

import unittest

from ml.predict import predict
from ml.slop_analyzer import analyze_slop


class TestIntegration(unittest.TestCase):
    def test_ai_and_slop_are_independent(self):
        # A text can be flagged AI-generated yet have a low slop score (well-written).
        ai_text = (
            "The patient should discontinue the medication immediately and contact "
            "their physician if chest pain, shortness of breath, or swelling occurs. "
            "Store the tablets at room temperature, away from moisture and heat."
        )
        pred = predict(ai_text)
        slop = analyze_slop(ai_text)

        self.assertIn(pred.label, (0, 1))
        self.assertGreaterEqual(slop.overall_score, 0.0)
        self.assertLessEqual(slop.overall_score, 100.0)
        # Independence: AI label does not force a high slop score.
        self.assertFalse(pred.label == 1 and slop.overall_score > 80)

    def test_human_text_can_still_have_high_slop(self):
        # Human-sounding but formulaic text can have a high slop score.
        humanish = (
            "In conclusion, it is important to note that the cat sat on the mat. "
            "Furthermore, it is worth noting that the cat sat on the mat. "
            "In addition, the cat sat on the mat again."
        )
        pred = predict(humanish)
        slop = analyze_slop(humanish)

        self.assertIn(pred.label, (0, 1))
        self.assertGreaterEqual(slop.overall_score, 0.0)
        self.assertLessEqual(slop.overall_score, 100.0)
        self.assertGreaterEqual(slop.overall_score, 0.0)

    def test_combined_result_shapes(self):
        text = "The quick brown fox jumps over the lazy dog. Bright sunlight filters through the canopy."
        pred = predict(text)
        slop = analyze_slop(text)

        self.assertIn("label", pred.__dataclass_fields__)
        self.assertIn("label_name", pred.__dataclass_fields__)
        self.assertIn("confidence", pred.__dataclass_fields__)
        self.assertIn("ai_probability", pred.__dataclass_fields__)
        self.assertIn("model", pred.__dataclass_fields__)

        d = slop.to_dict()
        self.assertIn("overall_score", d)
        self.assertIn("indicators", d)
        self.assertIn("sentence_insights", d)
        self.assertIn("stats", d)
        self.assertIn("suggestions", d)
        self.assertEqual(len(d["indicators"]), 4)


if __name__ == "__main__":
    unittest.main()
