from typing import Protocol
from interview.models import Evaluation

class Evaluator(Protocol):
    # this is a description of a shape of an object, not a concrete implementation
    # It's a description of waht a evaluator should look like.
    def evaluate(self, question: str, answer: str) -> Evaluation:
        ...
    
    def run_interview(
        interview_type: str,
        evaluator: Evaluator,
    ):
        ...