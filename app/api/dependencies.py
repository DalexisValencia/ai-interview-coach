from evaluation.evaluator import Evaluator
from evaluation.evaluator_factory import create_evaluator
from history.json_session_repository import JsonSessionRepository
from history.session_repository import SessionRepository
from interview.interview_service import InterviewService

def get_evaluator() -> Evaluator:
    return create_evaluator()

def get_interview_service() -> InterviewService:
    return InterviewService(evaluator=get_evaluator())

def get_session_repository() -> SessionRepository:
    return JsonSessionRepository()