from dataclasses import dataclass

@dataclass(frozen=True)
class InterviewQuestion:
    text: str
    category: str
    difficulty: str
    
QUESTION_BANK = [
    InterviewQuestion(
        text="What is the difference between a list and a tuple in Python?",
        category="technical",
        difficulty="junior",
    ),
    InterviewQuestion(
        text="How do you handle errors in a Python application?",
        category="technical",
        difficulty="mid",
    ),
    InterviewQuestion(
        text="How would you design a scalable backend for a growing application?",
        category="technical",
        difficulty="senior",
    ),
    InterviewQuestion(
        text="Tell me about a challenging problem you solved at work.",
        category="behavioral",
        difficulty="junior",
    ),
    InterviewQuestion(
        text="Describe a disagreement with a teammate and how you resolved it.",
        category="behavioral",
        difficulty="mid",
    ),
    InterviewQuestion(
        text="Tell me about a technical decision you made that affected multiple teams.",
        category="behavioral",
        difficulty="senior",
    ),
    InterviewQuestion(
        text="How do you help a teammate who is struggling with a task?",
        category="leadership",
        difficulty="junior",
    ),
    InterviewQuestion(
        text="How do you give constructive feedback to a teammate?",
        category="leadership",
        difficulty="mid",
    ),
    InterviewQuestion(
        text="How would you lead a team through a major architectural change?",
        category="leadership",
        difficulty="senior",
    ),
]