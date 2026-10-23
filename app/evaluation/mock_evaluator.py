from interview.models import Evaluation

class MockEvaluator:
    def evaluate(self, question, answer):
        return Evaluation(
            grammar = 8,
            vocabulary = 7,
            clarity=8,
            fluency=7,
            relevance=9,
            strengths= [
                "The answer is relevant to the question.",
                "The main idea is easy to understand.",
                "The candidate provides a professional response.",
            ],
            improvements = [
                "Use more precise technical vocabulary.",
                "Connect ideas with more natural transitions.",
                "Avoid repeating the same expressions.",
            ],
            better_answer = (
                "A more natural and structured version of the answer "
                "would provide a clear situation, explain the actions taken, "
                "and finish with the result."
            )
        )