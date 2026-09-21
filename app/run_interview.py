from questions import QUESTIONS

def run_interview(interview_type, evaluator):
    questions = QUESTIONS[interview_type]
    answers = []

    for index, question in enumerate(questions, start=1): #enumerate: Convert a tuple in a number
        print()
        print(f"Question {index}/{len(questions)}") #Len: return the number of item in a list
        print()
        print(f'"{question}"')

        answer = input("> ")

        print()
        print("Evaluating your answer...")

        try: 
            feedback = evaluator.evaluate(question, answer)
        except Exception as error:
            print()
            print("Something wenrt wrong while evaluating tour answer.")
        
        evaluation = evaluator.evaluate(question, answer)

        print()
        print("AI FEEDBACK")
        print("-" * 40)
        print(feedback)
        print(f"Grammar:       {evaluation.grammar}/10")
        print(f"Vocabulary:    {evaluation.vocabulary}/10")
        print(f"Clarity:       {evaluation.clarity}/10")
        print(f"Fluency:       {evaluation.fluency}/10")
        print(f"Relevance:     {evaluation.relevance}/10")
        
        print()
        print("Strengths:")
        
        for strength in evaluation.strengths:
            print(f"- {strength}")
        
        print()
        print("Areas to improve:")
        
        for improvement in evaluation.improvements:
            print(f" -{improvement}")
            
        print()
        print("Better answer")
        print(evaluation.better_answer)

        print("-" * 40)
        
        answers.append({
            "question": question,
            "answer": answer,
            "evaluation": evaluation
        })

    return answers