import json
import os

from openai import OpenAI, RateLimitError
from models import Evaluation
from dotenv import load_dotenv

load_dotenv()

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

    {{
        "grammar": 8,
        "vocabulary": 7,
        "clarity": 8,
        "fluency": 7,
        "relevance": 9,
        "strengths": [
            "strength 1",
            "strength 2",
            "strength 3"
        ],
        "improvements": [
            "improvement 1",
            "improvement 2",
            "improvement 3"
        ],
        "better_answer": "A more natural version of the answer."
    }}
    """
    
        try:
            response = self.client.responses.create(
                model="gpt-5.6",
                input=prompt,
            )
            
            data = json.loads(response.output_text)
            return Evaluation(
                grammar=data["grammar"],
                vocabulary=data["vocabulary"],
                clarity=data["clarity"],
                fluency=data["fluency"],
                relevance=data["relevance"],
                strengths=data["strengths"],
                improvements=data["improvements"],
                better_answer=data["better_answer"]
            )
            # Evaluation(**data) --- IGNORE ---
        except RateLimitError:
            raise RuntimeError(
                "The AI service is currently unavailable "
                "becasuse there are no available API credits"
            )
    