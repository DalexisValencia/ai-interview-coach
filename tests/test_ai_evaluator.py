# run test = python -m unittest discover -s tests -v
import sys
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

APP_DIR = Path(__file__).resolve().parents[1] / "app"
sys.path.insert(0, str(APP_DIR))

from evaluation.ai_evaluator import AIEvaluator
from openai import APIConnectionError, RateLimitError

class TestAIEvaluatorErrors(unittest.TestCase):
    def setUp(self):
        with patch("evaluation.ai_evaluator.OpenAI"):
            self.evaluator = AIEvaluator.__new__(AIEvaluator)
            self.evaluator.client = Mock();
    
    def test_handles_rate_limit_error(self):
        self.evaluator.client.responses.create.side_effect = (
            RateLimitError(
                message="Rate limit reached",
                response=Mock(status_code=429, headers={}),
                body={"error": {"message": "Rate limit reached"}},
            )
        )
        
        with self.assertRaisesRegex(RuntimeError, "rate limit"):
            self.evaluator.evaluate("Question", "Answer")
    
    def test_handles_connection_error(self):
        self.evaluator.client.responses.create.side_effect = (
             APIConnectionError(request=Mock())
        )
        
        with self.assertRaisesRegex(RuntimeError, "connect"):
            self.evaluator.evaluate("Question", "Answer")
            
if __name__ == "__main__":
    unittest.main()