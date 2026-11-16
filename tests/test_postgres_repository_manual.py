

import unittest
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from database.connection import SessionLocal
from database.models import InterviewSession as DBInterviewSession

from history.postgres_session_repository import (
    PostgresSessionRepository,
)

from interview.models import (
    Answer,
    Evaluation,
    InterviewSession,
)


class TestPostgresSessionRepository(unittest.TestCase):

    def test_save_and_get_all(self):

        repository = PostgresSessionRepository()

        original_session = InterviewSession(
            interview_type="technical",
            difficulty="junior",
            answers=[
                Answer(
                    question="What is dependency injection?",
                    response="It is a technique for providing dependencies.",
                    evaluation=Evaluation(
                        grammar=90,
                        vocabulary=85,
                        clarity=90,
                        fluency=80,
                        relevance=95,
                        strengths=["Clear explanation"],
                        improvements=["Provide an example"],
                        better_answer="Dependency injection is a design "
                        "technique where dependencies are provided "
                        "externally.",
                    ),
                )
            ],
        )

        repository.save(original_session)

        sessions = repository.get_all()

        saved_session = sessions[-1]

        self.assertEqual(
            saved_session.interview_type,
            original_session.interview_type,
        )

        self.assertEqual(
            saved_session.difficulty,
            original_session.difficulty,
        )

        self.assertEqual(
            len(saved_session.answers),
            1,
        )

        self.assertEqual(
            saved_session.answers[0].evaluation.grammar,
            90,
        )
    
    def test_save_rolls_back_when_evaluation_is_invalid(self):
        repository = PostgresSessionRepository()

        category = "repository-rollback-test"

        invalid_session = InterviewSession(
            interview_type=category,
            difficulty="junior",
            answers=[
                Answer(
                    question="What is a database transaction?",
                    response="A group of operations.",
                    evaluation=Evaluation(
                        grammar=150,  # Invalid: maximum is 100
                        vocabulary=85,
                        clarity=90,
                        fluency=80,
                        relevance=95,
                        strengths=["Clear explanation"],
                        improvements=["Provide more detail"],
                        better_answer="A transaction is a logical unit of database operations.",
                    ),
                )
            ],
        )

        with self.assertRaises(IntegrityError):
            repository.save(invalid_session)

        with SessionLocal() as db:
            saved_session = db.scalar(
                select(DBInterviewSession).where(
                    DBInterviewSession.category == category
                )
            )

        self.assertIsNone(saved_session)


if __name__ == "__main__":
    unittest.main()

