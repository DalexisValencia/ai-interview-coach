from interview_service import InterviewService
from models import InterviewSession
from questions import QUESTIONS

def _show_feedback(answer) -> None:
    evaluation = answer.evaluation
    
    print()
    print("AI FEEDBACK")
    print("-" * 40)
    print(f"Grammar:       {evaluation.grammar}/10")
    print(f"Vocabulary:    {evaluation.vocabulary}/10")
    print(f"Clarity:       {evaluation.clarity}/10")
    print(f"Fluency:       {evaluation.fluency}/10")
    print(f"Relevance:     {evaluation.relevance}/10")
    
    print("\nStrengths:")
    for strength in evaluation.strengths:
        print(f"- {strength}")

    print("\nAreas to improve:")
    for improvement in evaluation.improvements:
        print(f"- {improvement}")

    print("\nA more natural answer:")
    print(evaluation.better_answer)
    print("-" * 40)

def run_interview(
    interview_type: str, 
    service: InterviewService,
) -> InterviewSession:
    
    questions = QUESTIONS[interview_type]
    
    if questions is None:
        raise ValueError(
            f"Unknown interview type: {interview_type}"
        )
    
    session = InterviewSession(
        interview_type=interview_type,
        answers=[]
    )
    
    for index, question in enumerate(questions, start=1): #enumerate: Convert a tuple in a number
        print()
        print(f"Question {index}/{len(questions)}") #Len: return the number of item in a list
        print()
        print(f'"{question}"')

        response = input("> ").strip()
        
        while not response:
            print("Your answer cannot be empty. Please try again.")
            response = input("> ").strip()

        print("Evaluating your answer...")

        try: 
            answer = service.process_answers(question, response)
        except RuntimeError  as error:
            print(f"\nEvaluation failed: {error}")
            print("The interview will end with the answers completed so far.")
            return session

        session.answers.append(answer)
        _show_feedback(answer)

    return session