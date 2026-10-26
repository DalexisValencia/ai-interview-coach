# python -m unittest tests/test_json_repository.py
import tempfile
import unittest
from pathlib import Path

from app.history.json_session_repository import JsonSessionRepository
from app.interview.models import Answer, Evaluation, InterviewSession


class TestJsonRepository(unittest.TestCase):

    def setUp(self):
        # Create a temporary directory for each test.
        self.temp_directory = tempfile.TemporaryDirectory()
        self.file_path = Path(self.temp_directory.name) / "sessions.json"
        
        # Give the repository a file path dedicated to this test.
        self.repository = JsonSessionRepository(self.file_path)
        
        # Create a sample interview session to reuse in our tests.
        evaluation = Evaluation(
            grammar=8,
            vocabulary=7,
            clarity=9,
            fluency=8,
            relevance=9,
            strengths=["Clear explanation"],
            improvements=["Use more precise vocabulary"],
            better_answer="A more polished answer.",
        )
        
        answer = Answer(
            question="How do you handle errors?",
            response="I use exceptions and logging.",
            evaluation=evaluation,
        )

        self.sample_session = InterviewSession(
            interview_type="technical",
            answers=[answer],
        )
    
    # Remove the temporary directory after each test.
    def tearDown(self):
        self.temp_directory.cleanup()
    
    def test_get_all_returns_empty_list_when_file_is_missing(self):
        sessions = self.repository.get_all()
        self.assertEqual(sessions, [])
    
    def test_save_and_reload_session(self):
        self.repository.save(self.sample_session)
        
        sessions = self.repository.get_all()
        
        self.assertEqual(len(sessions), 1)
        self.assertEqual
        
    def test_save_multiple_sessions(self):
        self.repository.save(self.sample_session)
        self.repository.save(self.sample_session)
        
        sessions = self.repository.get_all()
        self.assertEqual(len(sessions), 2)
        self.assertEqual(
            sessions,
            [
                self.sample_session,
                self.sample_session,
            ]
        )
    
    def test_invalid_json_clear_error(self):
        self.file_path.write_text("{invalid", encoding="utf-8")
        
        with self.assertRaisesRegex(
            RuntimeError, 
            "invalid JSON"
        ):
            self.repository.get_all()

if __name__ == "__main__":
    unittest.main()