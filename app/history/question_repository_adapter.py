from history.question_repository import QuestionRepository
from interview.questions import QUESTIONS

class StaticQuestionsRepository:
    def get_questions(
        self,
        interview_type: str
    ) -> list[str]:
        questions = QUESTIONS.get(interview_type)
        
        if questions is None:
            raise ValueError(
                f"Unknown interview type: {interview_type}"
            )
        
        return questions