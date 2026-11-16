import json
from dataclasses import asdict
from pathlib import Path

from interview.models import Answer, Evaluation, InterviewSession

class JsonSessionRepository:
    def __init__(self, file_path: Path | None = None) -> None:
        project_root = Path(__file__).resolve().parents[2]
        
        self.file_path = file_path or (
            project_root / "data" / "interview_sessions.json"
        )
        
    def save(self, session: InterviewSession) -> None:
        sessions = self.get_all()
        sessions.append(session)
        
        self.file_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )
        
        temporary_path = self.file_path.with_suffix(".tmp")
        
        try:
            temporary_path.write_text(
                # asdict converts your dataclasses into JSON-compatible dictionaries
                json.dumps(
                    [asdict(item) for item in sessions],
                    indent=2,
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )
            temporary_path.replace(self.file_path)
        finally: 
            temporary_path.unlink(missing_ok=True)
    
    # returns an empty list when no history exists yet
    def get_all(self) -> list[InterviewSession]:
        if not self.file_path.exists():
            return []
        
        try:
            data = json.loads(
                self.file_path.read_text(encoding="utf-8")
            )
        except json.JSONDecodeError as error:
            raise RuntimeError(
                f"Session history contains invalid JSON: {self.file_path}"
            ) from error
            
        if not isinstance(data, list):
            raise RuntimeError(
                "Session history must contains a JSON list."
            )
            
        try:
            return [self._to_session(item) for item in data]
        except (KeyError, TypeError, ValueError) as error:
            raise RuntimeError(
                "Session history contains invalid session data."
            ) from error

    # reconstructs the original domain objects when history is loaded
    @staticmethod
    def _to_session(data: dict) -> InterviewSession:
        answers = []
        
        for item in data["answers"]:
            evaluation = Evaluation(**item["evaluation"])
            answers.append(
                Answer(
                    question=item["question"],
                    response=item["response"],
                    evaluation=evaluation,
                )
            )
        
        return InterviewSession(
            interview_type=data["interview_type"],
            answers=answers,
            difficulty=data.get("difficulty"),
        )
        