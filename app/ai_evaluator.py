import os
from openai import OpenAI, RateLimitError

class AIEvaluator:
    def __init__(self):
        api_key = os.getenv("OPENAI_API_KEY")

        if not api_key:
            raise ValueError("OPENAI_API_KEY is not configured.")

        self.client = OpenAI(api_key=api_key)

    def evaluate(self, question, answer):
        prompt = f"""
    You are an english-speaking technical job interviewer.
    Evaluate the candidate's answers to the following interview question.

    Question:
    {question}

    Candidate's answer:
    {answer}

    Evaluate these areas from 1 to 10:

    - grammar
    - vocabulary
    - clarity
    - fluency
    - relevance

    Give concise, practical feedback.

   Also provide:
    - 3 strengths
    - 3 areas for improvement
    - a more natural version of the answer

    Return the evaluation as JSON with exactly these keys:

    grammar
    vocabulary
    clarity
    fluency
    relevance
    strengths
    improvements
    better_answer
    """
    
        try:
            response = self.client.responses.create(
                model="gpt-5.6",
                input=prompt,
            )
            print(response, "response")
            return response.output_text
        except RateLimitError:
            return {
                "error": True,
                "message": (
                    "The AI service is currently unavailable ",
                    "becasuse there are no available API credits"
                )
            }
    