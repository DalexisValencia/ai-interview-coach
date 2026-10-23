from evaluation.evaluator import Evaluator
from interview.models import Answer, InterviewSession
from interview.questions import QUESTIONS

# This class is responsible for running the interview and collecting the answers.

# In architecture terms, this service is an "orchestration".
# It coordinates:
# - Get Questions
# - Process answer
# - Evaluate answer
# - Create answer
# - Add Answer to Session

# But it does not implement all those responsibilities itself.
# For example  self.evaluator.evaluate(...) the service says to the evaluator
# "Hey, please evaluate this answer for me" and the evaluator does it.

# That's 
# Dependecy inversion 
# + Dependency Injection 
# + Separation of concerns 
# + Single Responsibility Principle 
# + Open/Closed Principle

class InterviewService:
    
    def __init__(self, evaluator: Evaluator):
        self.evaluator = evaluator
        
    def process_answers(self, question: str, response: str) -> Answer:
        evaluation = self.evaluator.evaluate(
            question,
            response,
        )
        
        return Answer(
            question=question,
            response=response,
            evaluation=evaluation
        )