import os

from ai_evaluator import AIEvaluator
from mock_evaluator import MockEvaluator 

def create_evaluator():
    use_mock = os.getenv("USE_MOCK_AI", "true").lower() == "true"
    
    if use_mock:
        return MockEvaluator()
    
    return AIEvaluator()