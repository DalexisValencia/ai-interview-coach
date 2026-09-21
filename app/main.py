import main_header
import run_interview
from evaluator_factory import create_evaluator
from report import show_report

evaluator = create_evaluator()

def choose_interview():
    print("Choose an interview")
    print()
    print("1. Technical")
    print("2. Behavioral")
    print("3. Leadership")
    print()

    choice = input("Choice: ")

    interview_types = {
        "1": "technical",
        "2": "behavioral",
        "3": "leadership"
    }

    print(choice, "this is my choice")

    return interview_types.get(choice)
    
def main():
    main_header.show_header()

    name = input("What's your name: ")
    print()

    print(f"Nice to meet you {name}!")
    print("Let's start with your interview.")

    interview_type = choose_interview()

    if interview_type is None:
        print("Invalid choice.")
        return

    print()
    print(f"Starting {interview_type} interview...")
    print()

    answers = run_interview.run_interview(interview_type, evaluator)
    show_report(answers)
    
    print()
    print("=" * 40)
    print("          INTERVIEW COMPLETE")
    print("=" * 40)
    print()

    print("Your answers were:")
    print(len(answers))
    

if __name__ == "__main__":
    main()