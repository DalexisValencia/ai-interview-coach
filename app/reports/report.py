from interview.models import InterviewSession

def calculate_average(session: InterviewSession) -> float:
    if not session.answers:
        return 0.0
    
    total = 0
    score_count = 0
    
    for answer in session.answers:
        evaluation = answer.evaluation
        # When you use AI, please be careful with this report.
        # Reorganize the function to maintain clear responsabilities.
        scores = (
            evaluation.grammar, 
            evaluation.vocabulary,
            evaluation.clarity,
            evaluation.fluency,
            evaluation.relevance
        )
        
        total += sum(scores)
        score_count += len(scores)
        
    return  total / score_count if score_count > 0 else 0.0

def show_report(session: InterviewSession):
    
    # This is called a list comprehension
    # evaluations = [
    #    item["evaluation"]
    #    for item in answers
    # ]
    
    average = calculate_average(session)
    
    print()
    print("=" * 40)
    print("          INTERVIEW REPORT")
    print("=" * 40)
    print()
    
    print(f"Interview type: {session.interview_type}")
    print(f"Overall score:  {average: .1f}/10")
    
    if not session.answers:
        print("No answers were provided.")
        return

    print("\nQuestion scores:")
    
    for index, answer in enumerate(session.answers, start=1):
        evaluation = answer.evaluation
        
        question_average = (
            evaluation.grammar
            + evaluation.vocabulary
            + evaluation.clarity
            + evaluation.fluency
            + evaluation.relevance
        ) / 5
        
        print(f"Question {index}: {question_average:.1f}/10")