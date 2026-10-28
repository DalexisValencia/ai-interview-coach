from history.session_repository import SessionRepository
from interview.models import InterviewSession

def get_interview_history(
    repository: SessionRepository,
) -> list[InterviewSession]:
    """Return all previously saved interview sessions."""
    return repository.get_all()