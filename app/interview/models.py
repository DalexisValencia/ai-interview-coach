from dataclasses import dataclass

# Models are pretty similar to interfaces in typescript.
# They are used to model the structure of the data

@dataclass
class Evaluation:
    grammar: int
    vocabulary: int
    clarity: int
    fluency: int
    relevance: int
    strengths: list[str]
    improvements: list[str]
    better_answer: str
    
@dataclass
class Answer:
    question: str
    response: str
    evaluation: Evaluation
    
@dataclass
class InterviewSession:
    interview_type: str
    answers: list[Answer]
    difficulty: str | None = None
    