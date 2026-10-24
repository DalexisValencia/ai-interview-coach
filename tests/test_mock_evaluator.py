
import sys
import unittest
from pathlib import Path

# Make the app modules importable from the project root.
APP_DIR = Path(__file__).resolve().parents[1] / "app"
sys.path.insert(0, str(APP_DIR))

from evaluation.mock_evaluator import MockEvaluator
from interview.models import Evaluation


class TestMockEvaluator(unittest.TestCase):

    def setUp(self):
        self.evaluator = MockEvaluator()

    def test_returns_an_evaluation_object(self):
        result = self.evaluator.evaluate(
            "What is separation of concerns?",
            "It means separating different responsibilities.",
        )

        self.assertIsInstance(result, Evaluation)

    def test_returns_valid_scores(self):
        result = self.evaluator.evaluate(
            "What is separation of concerns?",
            "It means separating different responsibilities.",
        )

        scores = [
            result.grammar,
            result.vocabulary,
            result.clarity,
            result.fluency,
            result.relevance,
        ]

        for score in scores:
            with self.subTest(score=score):
                self.assertGreaterEqual(score, 0)
                self.assertLessEqual(score, 10)

    def test_returns_feedback_fields(self):
        result = self.evaluator.evaluate(
            "What is separation of concerns?",
            "It means separating different responsibilities.",
        )

        self.assertIsInstance(result.strengths, list)
        self.assertIsInstance(result.improvements, list)
        self.assertIsInstance(result.better_answer, str)

        self.assertGreater(len(result.strengths), 0)
        self.assertGreater(len(result.improvements), 0)
        self.assertTrue(result.better_answer.strip())


if __name__ == "__main__":
    unittest.main()
