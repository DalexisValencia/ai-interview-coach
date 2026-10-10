from question_repository import QuestionRepository
from evaluator import Evaluator
from models import InterviewSession
from questions import QUESTIONS

class  StartInterview:
    
    def __init__(
        self, 
        question_repository: QuestionRepository
        ):
        
        self.question_repository = question_repository
    
    def execute(
        self,
        interview_type: str,
    ) -> InterviewSession:
        questions = self.question_repository.get_questions(
            interview_type
        )
        
        session = InterviewSession(
            interview_type=interview_type,
            answers=[]
        )
        
        return session