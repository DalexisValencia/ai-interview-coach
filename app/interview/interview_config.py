from dataclasses import dataclass

VALID_CATEGORIES = {
    "technical",
    "behavioral",
    "leadership",
}

VALID_DIFFICULTIES = {
    "junior",
    "mid",
    "senior",
}

# This gives the configuration clear structure and validates it when it's created.
# frozen=True also prevents its field from being reassigned before creation

@dataclass(frozen=True)
class InterviewConfig:
    category: str
    difficulty: str
    question_count: int
    
    def __post_init__(self) -> None:
        if self.category not in VALID_CATEGORIES:
            raise ValueError(
                f"Unsupported interview Category {self.category}"
            )
        
        if self.difficulty not in VALID_DIFFICULTIES:
            raise ValueError(
                f"Unuspported difficulty {self.difficulty}"
            )
        
        if self.question_count < 1:
            raise ValueError(
                "The number of questions must be at least 1."
            )
