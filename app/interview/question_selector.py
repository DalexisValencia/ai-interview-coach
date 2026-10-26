import random

from interview.interview_config import InterviewConfig
from interview.question_bank import (
    QUESTION_BANK,
    InterviewQuestion
)

class QuestionSelector:
    def __init__(
        self,
        questions: list[InterviewQuestion] | None = None,
    ) -> None:
        self.questions = (
            questions if questions is not None else QUESTION_BANK
        )
        
    def select(
        self,
        config: InterviewConfig,
    ) -> list[InterviewQuestion]:
        matching_questions = [
            question
            for question in self.questions
            if question.category == config.category
            and question.difficulty == config.difficulty
        ]
        
        if len(matching_questions) < config.question_count:
            raise ValueError(
                f"Requested {config.question_count} questions for "
                f"category '{config.category}' and difficulty "
                f"'{config.difficulty}', but only "
                f"{len(matching_questions)} are available"
            )
        
        return random.sample(
            matching_questions,
            k=config.question_count
        )