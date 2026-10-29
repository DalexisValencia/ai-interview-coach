from typing import Annotated, Literal
from pydantic import BaseModel, Field

InterviewCategory =  Literal[
    "technical",
    "behavioral",
    "leadership",
]

InterviewLevel = Literal[
    "junior",
    "mid",
    "senior",
]   

class InterviewCreate (BaseModel):
    category: InterviewCategory
    level: InterviewLevel
    question_count: int = Field(ge=1, le=20)
    
class InterviewStarted(BaseModel):
    category: InterviewCategory
    level: InterviewLevel
    questions: list[str]

class AnswerEvaluationRequest(BaseModel):
    question: str = Field(min_length=1)
    answer: str = Field(min_length=1)

class EvaluationResponse(BaseModel):
    grammar: int
    vocabulary: int
    clarity: int
    fluency: int
    relevance: int
    strengths: list[str]
    improvements: list[str]
    better_answer: str

class InterviewHistoryItem(BaseModel):
    interview_type: str
    answers: list[dict]
    
class InterviewHistoryResponse(BaseModel):
    sessions: list[InterviewHistoryItem]