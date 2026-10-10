from typing import Protocol

class QuestionRepository(Protocol):
    def get_questions(
        self,
        interview_type: str
    ) -> list[str]:
        ...