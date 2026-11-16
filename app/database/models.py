from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    BigInteger,
    CheckConstraint,
    DateTime,
    ForeignKey,
    Identity,
    Numeric,
    String,
    Text,
    UniqueConstraint,
    func,
)

from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.interview.models import Evaluation
from database.base import Base

class User(Base):
    __tablename__ = "users"
    
    id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(always=True),
        primary_key=True,
    )
    
    full_name: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )
    
    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False,
    )
    
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
    
    sessions: Mapped[list["InterviewSession"]] = relationship(
        back_populates="user",
        passive_deletes=True,
    )
    

class InterviewSession(Base):
    __tablename__ = "interview_sessions"
    
    __table_args__ = (
        CheckConstraint(
            "difficulty IN ('junior', 'mid', 'senior')",
            name="check_difficulty"
        ),
    )
    
    id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(always=True),
        primary_key=True,
    )
    
    user_id: Mapped[int | None] = mapped_column(
        BigInteger,
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=True,
    )
    
    category: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )
    
    difficulty: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True,
    )
    
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
    
    user: Mapped["User"] = relationship(
        back_populates="sessions",
    )
    
    answers: Mapped[list["Answer"]] = relationship(
        back_populates="interview_session",
        passive_deletes=True,
    )
    
class Answer(Base):
    __tablename__ = "answers"
    
    id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(always=True),
        primary_key=True,
    )
    
    session_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "interview_sessions.id",
            ondelete="CASCADE"
        ),
        nullable=False,
    )
    
    question: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )
    
    response: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )
    
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
    
    interview_session: Mapped["InterviewSession"] = relationship(
        back_populates="answers",
    )
    
    evaluation: Mapped["Evaluation | None"] = relationship(
        back_populates="answer",
        uselist=False,
        passive_deletes=True,
    )
    
class Evaluation(Base):
    __tablename__ = "evaluations"
    
    __table_args__ = (
        CheckConstraint(
            "grammar BETWEEN 0 AND 100",
            name="check_grammar",
        ),
        CheckConstraint(
            "vocabulary BETWEEN 0 AND 100",
            name="check_vocabulary",
        ),
        CheckConstraint(
            "clarity BETWEEN 0 AND 100",
            name="check_clarity",
        ),
        CheckConstraint(
            "fluency BETWEEN 0 AND 100",
            name="check_fluency",
        ),
        CheckConstraint(
            "relevance BETWEEN 0 AND 100",
            name="check_relevance",
        ),
        CheckConstraint(
            "jsonb_typeof(strengths) = 'array'",
            name="check_strengths_array",
        ),
        CheckConstraint(
            "jsonb_typeof(improvements) = 'array'",
            name="check_improvements_array",
        ),
        UniqueConstraint(
            "answer_id",
            name="uq_evaluations_answer_id"
        ),
    )
    
    id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(always=True),
        primary_key=True,
    )
    
    answer_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "answers.id",
            ondelete="CASCADE",
        ),
        nullable=False,
    )
    
    grammar: Mapped[Decimal] = mapped_column(
        Numeric(5, 2),
        nullable=False,
    )
    
    vocabulary: Mapped[Decimal] = mapped_column(
        Numeric(5, 2),
        nullable=False,
    )

    clarity: Mapped[Decimal] = mapped_column(
        Numeric(5, 2),
        nullable=False,
    )

    fluency: Mapped[Decimal] = mapped_column(
        Numeric(5, 2),
        nullable=False,
    )

    relevance: Mapped[Decimal] = mapped_column(
        Numeric(5, 2),
        nullable=False,
    )
    
    strengths: Mapped[list[str]] = mapped_column(
        JSONB,
        nullable=False,
        server_default="'[]'::jsonb",
    )
    
    improvements: Mapped[list[str]] = mapped_column(
        JSONB,
        nullable=False,
        server_default="'[]'::jsonb",
    )
    
    better_answer: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )
    
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
    
    answer: Mapped["Answer"] = relationship(
        back_populates="evaluation",
    )
    
    
    