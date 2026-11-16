# $env:PYTHONPATH = "app" python -m unittest tests/test_api.pyW
import unittest

from fastapi.testclient import TestClient

from api.dependencies import get_interview_service
from api.main import app
from app.interview.models import InterviewSession
from api.dependencies import get_session_repository

from interview.models import (
    Answer,
    Evaluation,
    InterviewSession,
)

class FakeIniterviewService:
    """Provides predictable evaluation results for API tests."""
    
    def process_answers(self, question:str, response: str) -> Answer:
        return Answer(
            question=question,
            response=response,
            evaluation=Evaluation(
                grammar=8,
                vocabulary=7,
                clarity=8,
                fluency=7,
                relevance=9,
                strengths=["Clear explanation"],
                improvements=["Add a concrete example"],
                better_answer="I handle errors using appropriate error boundaries and try-except blocks.",
            ),
        )

class FakeSessionRepository:
    def __init__(self):
        self.sessions = [
            InterviewSession(
                interview_type="technical",
                difficulty="junior",
                answers=[
                    Answer(
                        question="What is dependency injection?",
                        response="It provides dependencies externally.",
                        evaluation=Evaluation(
                            grammar=90,
                            vocabulary=85,
                            clarity=90,
                            fluency=80,
                            relevance=95,
                            strengths=["Clear explanation"],
                            improvements=["Provide an example"],
                            better_answer="Dependency injection provides dependencies from outside a component.",
                        ),
                    )
                ]
            )
        ]
    
    def save(self, session: InterviewSession) -> None:
        self.sessions.append(session)
    
    def get_all(self) -> list[InterviewSession]:
        return self.sessions

class TestInterviewAPI(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Reuse the real FastAPI app but replace the AI-dependent services
        app.dependency_overrides[get_interview_service] = (
            lambda: FakeIniterviewService()
        )
        cls.client = TestClient(app)
    
    @classmethod
    def tearDownClass(cls):
        # Prevent this test's override from affecting other tests.
        app.dependency_overrides.clear()
    
    def test_health_endpoint(self):
        response = self.client.get("/health")

        self.assertEqual(response.status_code, 200)
    
    def test_evaluate_answer_succesfully(self):
        response = self.client.post(
            "/interviews/evaluate",
            json={
                "question": "How do you handle errors in React?",
                "answer": "I use error boundaries and try-catch blocks.",
            },
        )
        
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["grammar"], 8)
        self.assertEqual(data["relevance"], 9)
        self.assertEqual(data["strengths"], ["Clear explanation"])
        
    def test_evaluate_rejects_missing_fields(self):
        response = self.client.post(
            "/interviews/evaluate",
            json={"question": "How do you handle errors?"},
        )
        
        self.assertEqual(response.status_code, 422)
    
    def test_list_interview_history_with_fake_repository(self):
        fake_repository = FakeSessionRepository()

        app.dependency_overrides[get_session_repository] = (
            lambda: fake_repository
        )

        try:
            with TestClient(app) as client:
                response = client.get("/interviews/history")

            self.assertEqual(response.status_code, 200)

            data = response.json()

            self.assertEqual(len(data["sessions"]), 1)
            self.assertEqual(
                data["sessions"][0]["interview_type"],
                "technical",
            )
            self.assertEqual(
                data["sessions"][0]["answers"][0]["evaluation"]["grammar"],
                90,
            )

        finally:
            app.dependency_overrides.clear()
        
if __name__ == "__main__":
    unittest.main()
