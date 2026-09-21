from models import Evaluation

def calculate_average(evaluations):
    total = 0
    
    for evaluation in evaluations:
        total += (
            evaluation.grammar + 
            evaluation.vocabulary +
            evaluation.clarity +
            evaluation.fluency +
            evaluation.relevance
        )
    
    return  total / (len(evaluations) * 5)

def show_report(answers):
    # This is called a list comprehension
    evaluations = [
        item["evaluation"]
        for item in answers
    ]
    
    average = calculate_average(evaluations)
    
    print()
    print("=" * 40)
    print("          INTERVIEW REPORT")
    print("=" * 40)
    print()
    
    print(f"Overall score:  {average: .1f}/10")
    print()
    
    print("Question scores: ")
    print()
    
    for index, evaluation in enumerate(evaluations, start=1):
        question_average = (
            evaluation.grammar
            + evaluation.vocabulary
            + evaluation.clarity
            + evaluation.fluency
            + evaluation.relevance
        ) / 5
        
        print(f"Question {index}: {question_average:.1f}/10")