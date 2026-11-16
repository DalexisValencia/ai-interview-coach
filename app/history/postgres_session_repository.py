from sqlalchemy import select
from sqlalchemy.orm import selectinload

from database.connection import SessionLocal
from database.models import (
    Answer as DBAnswer,
    Evaluation as DBEvaluation,
    InterviewSession as DBInterviewSession,
)

from interview.models import ( 
    Answer,
    Evaluation,
    InterviewSession
)

class PostgresSessionRepository:
    def save(self, session: InterviewSession) -> None:
        # Each save operation is handled as one transaction
        with SessionLocal.begin() as db:
            db_session = DBInterviewSession(
                user_id=None,
                category=session.interview_type,
                difficulty=session.difficulty,
            )
            
            for answer in session.answers:
                
                db_answers = DBAnswer(
                    question=answer.question,
                    response=answer.response,
                )
                
                db_evaluation = DBEvaluation(
                    grammar=answer.evaluation.grammar,
                    vocabulary=answer.evaluation.vocabulary,
                    clarity=answer.evaluation.clarity,
                    fluency=answer.evaluation.fluency,
                    relevance=answer.evaluation.relevance,
                    strengths=answer.evaluation.strengths,
                    improvements=answer.evaluation.improvements,
                    better_answer=answer.evaluation.better_answer,
                )
                
                db_answers.evaluation = db_evaluation
                db_session.answers.append(db_answers)
            
            
            db.add(db_session)
    
    def get_all(self) -> list[InterviewSession]:
        with SessionLocal() as db:
            statement = (
                select(DBInterviewSession)
                .options(
                    selectinload(
                        DBInterviewSession.answers
                    ).selectinload(
                        DBAnswer.evaluation
                    )
                )
                .order_by(
                    DBInterviewSession.created_at,
                    DBInterviewSession.id,
                )
            )
            
            db_sessions = db.scalars(statement).all()
            print(db_sessions)
            return [
                self._to_domain_session(item)
                for item in db_sessions
            ]
    
    @staticmethod
    def _to_domain_session(
        db_session: DBInterviewSession
    ) -> InterviewSession:
        answers = []
        
        for db_answer in db_session.answers:
            db_evaluation = db_answer.evaluation
            
            evaluation = Evaluation(
                grammar=int(db_evaluation.grammar),
                vocabulary=int(db_evaluation.vocabulary),
                clarity=int(db_evaluation.clarity),
                fluency=int(db_evaluation.fluency),
                relevance=int(db_evaluation.relevance),
                strengths=db_evaluation.strengths,
                improvements=db_evaluation.improvements,
                better_answer=db_evaluation.better_answer,
            )
            
            answers.append(
                Answer(
                    question=db_answer.question,
                    response=db_answer.response,
                    evaluation=evaluation,
                )
            )
        return InterviewSession(
            interview_type=db_session.category,
            answers=answers,
            difficulty=db_session.difficulty,
        ) 