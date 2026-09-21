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

        answers.append({
            "question": question,
            "answer": answer,
            "feedback": feedback
        })

        print()
        print("AI FEEDBACK")
        print("-" * 40)
        print(feedback)
        print("-" * 40)

    return answers