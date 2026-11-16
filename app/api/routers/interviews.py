import asyncio
import logging

from typing import Annotated, Literal

from fastapi import APIRouter, Query, HTTPException, status, Depends

from api.schemas import InterviewCreate
from api.dependencies import (
    get_interview_service,
    get_session_repository
)

from api.schemas import (
    AnswerEvaluationRequest,
    EvaluationResponse,
    InterviewCreate,
    InterviewHistoryItem,
    InterviewHistoryResponse,
    InterviewStarted,
)
from history.session_repository import SessionRepository
from interview.interview_config import InterviewConfig
from interview.interview_service import InterviewService
from interview.question_selector import QuestionSelector
from use_cases.view_interview_history import get_interview_history

# Initialize logger
logger = logging.getLogger(__name__)

# Lets us group related endpoints together before 
# registering them with the main application
router = APIRouter(
    prefix="/interviews", # this means the routes inside this router are grouped under that URL prefix
    tags=["interviews"],
)
@router.post(
    "",
    response_model=InterviewStarted,
    status_code=status.HTTP_201_CREATED,
)
def create_interview(
    payload: InterviewCreate,
) -> InterviewStarted:
    config = InterviewConfig(
        category=payload.category,
        difficulty=payload.level,
        question_count=payload.question_count
    )
    
    try:
        questions = QuestionSelector().select(config)
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail=str(error)
        )
            
    return InterviewStarted(
        category="technical",
        level="junior",
        questions=[question.text for question in questions],
    )
        
@router.post(
    "/evaluate",
    response_model=EvaluationResponse,
)
async def evaluate_answer(
    payload: AnswerEvaluationRequest,
    service: Annotated[
        InterviewService,
        Depends(get_interview_service),
    ]
) -> EvaluationResponse:
    try:
        # Run the existing synchronous evaluation in a worker thread
        # This prevents the blocking operation from blocking the event loop
        answer = await asyncio.to_thread(
            service.process_answers,
            question=payload.question,
            response=payload.answer,
        )
    except (RuntimeError, OSError) as error:
        logger.exception("Failed to evaluate interview answer")
        
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="The answer could not be evaluated right now.",
        ) from error
    
    return EvaluationResponse(
        grammar=answer.evaluation.grammar,
        vocabulary=answer.evaluation.vocabulary,
        clarity=answer.evaluation.clarity,
        fluency=answer.evaluation.fluency,
        relevance=answer.evaluation.relevance,
        strengths=answer.evaluation.strengths,
        improvements=answer.evaluation.improvements,
        better_answer=answer.evaluation.better_answer,
    )

@router.get(
    "/history",
    #response_model=InterviewHistoryResponse,
)
def list_interview_history(
    repository: SessionRepository = Depends(get_session_repository),
    # repository: Annotated[
        # SessionRepository,
        # declares a dependency that FastAPI resolves
        # when handling a request. It helps centralize object
        # constructions and makes it easier to override dependencies during testing
        # Depends(get_session_repository),
    # ],
) -> InterviewHistoryResponse:
    sessions = get_interview_history(repository)
    return InterviewHistoryResponse(
        sessions=[
            InterviewHistoryItem(
                interview_type=session.interview_type,
                answers=[
                    {
                        "question": answer.question,
                        "response": answer.response,
                        "evaluation": {
                            "grammar": answer.evaluation.grammar,
                            "vocabulary": answer.evaluation.vocabulary,
                            "clarity": answer.evaluation.clarity,
                            "fluency": answer.evaluation.fluency,
                            "relevance": answer.evaluation.relevance,
                            "strengths": answer.evaluation.strengths,
                            "improvements": answer.evaluation.improvements,
                            "better_answer": answer.evaluation.better_answer,
                        },
                    }
                    for answer in session.answers
                ],
            )
            for session in sessions
        ]
    )