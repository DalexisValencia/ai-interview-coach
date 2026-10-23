from typing import Protocol
from interview.models import InterviewSession

# Every object that wants to act as a session repository
# must provide these operations. This is called a "protocol" in Python.

class SessionRepository(Protocol):
    def save(self, session: InterviewSession) -> None:
        ...
        
    def get_all(self) -> list[InterviewSession]:
        ...