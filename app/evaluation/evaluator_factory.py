import os

from evaluation.ai_evaluator import AIEvaluator
from evaluation.evaluator import Evaluator
from evaluation.mock_evaluator import MockEvaluator
from config.settings import settings

# This function creates an evaluator 
# object based on the value of the USE_MOCK_AI environment variable.
# with a Evaluator object, we can evaluate the answers to the interview questions.
def create_evaluator() -> Evaluator:
    if settings.use_mock_ai:
        return MockEvaluator()
    
    return AIEvaluator()