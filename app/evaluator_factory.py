import os

from ai_evaluator import AIEvaluator
from evaluator import Evaluator
from mock_evaluator import MockEvaluator 

# This function creates an evaluator 
# object based on the value of the USE_MOCK_AI environment variable.
# with a Evaluator object, we can evaluate the answers to the interview questions.
def create_evaluator() -> Evaluator:
    use_mock = os.getenv("USE_MOCK_AI", "true").lower() == "true"
    
    if use_mock:
        return MockEvaluator()
    
    return AIEvaluator()