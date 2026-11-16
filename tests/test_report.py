
import sys
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

# Make the existing app modules importable from the project root.
APP_DIR = Path(__file__).resolve().parents[1] / "app"
sys.path.insert(0, str(APP_DIR))

from interview.models import Answer, Evaluation, InterviewSession
from reports.report import calculate_average, show_report

class TestCalculateAverage(unittest.TestCase):

    def test_returns_zero_when_session_has_no_answers(self):
        session = InterviewSession(
            interview_type="technical",
            answers=[],
            difficulty=None,
        )

        result = calculate_average(session)

        self.assertEqual(result, 0.0)

    def test_calculates_average_for_one_answer(self):
        evaluation = Evaluation(
            grammar=10,
            vocabulary=8,
            clarity=6,
            fluency=4,
            relevance=2,
            strengths=[],
            improvements=[],
            better_answer="",
        )

        answer = Answer(
            question="What is separation of concerns?",
            response="It separates responsibilities.",
            evaluation=evaluation,
        )

        session = InterviewSession(
            interview_type="technical",
            answers=[answer],
            difficulty=None,
        )

        result = calculate_average(session)

        self.assertEqual(result, 6.0)

    def test_calculates_average_across_multiple_answers(self):
        first_evaluation = Evaluation(
            grammar=10,
            vocabulary=8,
            clarity=6,
            fluency=4,
            relevance=2,
            strengths=[],
            improvements=[],
            better_answer="",
        )

        second_evaluation = Evaluation(
            grammar=8,
            vocabulary=8,
            clarity=8,
            fluency=8,
            relevance=8,
            strengths=[],
            improvements=[],
            better_answer="",
        )

        answers = [
            Answer("Question 1", "Answer 1", first_evaluation),
            Answer("Question 2", "Answer 2", second_evaluation),
        ]

        session = InterviewSession(
            interview_type="technical",
            answers=answers,
            difficulty=None,
        )

        result = calculate_average(session)

        self.assertEqual(result, 7.0)


class TestShowReport(unittest.TestCase):

    def test_displays_overall_and_question_scores(self):
        evaluation = Evaluation(
            grammar=10,
            vocabulary=8,
            clarity=6,
            fluency=4,
            relevance=2,
            strengths=[],
            improvements=[],
            better_answer="",
        )

        answer = Answer(
            question="What is separation of concerns?",
            response="It separates responsibilities.",
            evaluation=evaluation,
        )

        session = InterviewSession(
            interview_type="technical",
            answers=[answer],
            difficulty=None,
        )

        output = StringIO()

        with redirect_stdout(output):
            show_report(session)

        report_text = output.getvalue()

        self.assertIn("Interview type: technical", report_text)
        self.assertIn("Overall score:", report_text)
        self.assertIn("Question 1: 6.0/10", report_text)
        self.assertEqual(report_text.count("Overall score:"), 1)

    def test_displays_message_for_empty_session(self):
        session = InterviewSession(
            interview_type="technical",
            answers=[],
            difficulty=None,
        )

        output = StringIO()

        with redirect_stdout(output):
            show_report(session)

        self.assertIn(
            "No answers were provided.",
            output.getvalue(),
        )


if __name__ == "__main__":
    unittest.main()