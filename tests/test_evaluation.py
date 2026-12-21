"""Automated tests for Stage 4 evaluation (ml/evaluation.py).

Evaluates the saved model on the genuine held-out test set and verifies metric
bounds and confusion-matrix structure.
"""

import unittest

from ml.evaluation import LABEL_AI, LABEL_HUMAN, evaluate_on_test


class TestEvaluation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = evaluate_on_test()

    def test_report_fields(self):
        r = self.report
        self.assertGreater(r.n_test, 0)
        self.assertGreater(r.n_human, 0)
        self.assertGreater(r.n_ai, 0)
        self.assertEqual(r.n_human + r.n_ai, r.n_test)

    def test_metrics_in_bounds(self):
        r = self.report
        for name, val in [
            ("accuracy", r.accuracy),
            ("precision_human", r.precision_human),
            ("recall_human", r.recall_human),
            ("f1_human", r.f1_human),
            ("precision_ai", r.precision_ai),
            ("recall_ai", r.recall_ai),
            ("f1_ai", r.f1_ai),
            ("precision_macro", r.precision_macro),
            ("recall_macro", r.recall_macro),
            ("f1_macro", r.f1_macro),
        ]:
            self.assertGreaterEqual(val, 0.0, f"{name} out of bounds: {val}")
            self.assertLessEqual(val, 1.0, f"{name} out of bounds: {val}")

        if r.roc_auc == r.roc_auc:  # not NaN
            self.assertGreaterEqual(r.roc_auc, 0.0)
            self.assertLessEqual(r.roc_auc, 1.0)

    def test_confusion_matrix_structure(self):
        r = self.report
        cm = r.confusion_matrix
        self.assertEqual(len(cm), 2)
        self.assertEqual(len(cm[0]), 2)
        self.assertEqual(len(cm[1]), 2)
        total = sum(sum(row) for row in cm)
        self.assertEqual(total, r.n_test)

    def test_to_dict_structure(self):
        d = self.report.to_dict()
        self.assertIn("accuracy", d)
        self.assertIn("f1_macro", d)
        self.assertIn("roc_auc", d)
        self.assertIn("confusion_matrix", d)
        self.assertIn("false_positives", d)
        self.assertIn("false_negatives", d)
        self.assertIsInstance(d["false_positives"], list)
        self.assertIsInstance(d["false_negatives"], list)

    def test_false_positive_structure(self):
        for fp in self.report.false_positives:
            self.assertEqual(fp.true_label, LABEL_HUMAN)
            self.assertEqual(fp.predicted_label, LABEL_AI)
            self.assertGreaterEqual(fp.ai_score, 0.0)
            self.assertLessEqual(fp.ai_score, 1.0)

    def test_false_negative_structure(self):
        for fn in self.report.false_negatives:
            self.assertEqual(fn.true_label, LABEL_AI)
            self.assertEqual(fn.predicted_label, LABEL_HUMAN)
            self.assertGreaterEqual(fn.ai_score, 0.0)
            self.assertLessEqual(fn.ai_score, 1.0)


if __name__ == "__main__":
    unittest.main()
