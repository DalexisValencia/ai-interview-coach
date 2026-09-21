from dataclasses import dataclass

@dataclass
class Evaluation:
    grammar: int
    vocabulary: int
    clarity: int
    fluency: int
    relevance: int
    strengths: list[str]
    improvements: list[str]
    better_answer: (str)