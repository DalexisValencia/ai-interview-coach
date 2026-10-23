from dotenv import load_dotenv

from evaluation.evaluator_factory import create_evaluator
from interview.interview_service import InterviewService
from main_header import show_header
from interview.run_interview import run_interview
from reports.report import show_report

def choose_interview():
    print("Choose an interview")
    print()
    print("1. Technical")
    print("2. Behavioral")
    print("3. Leadership")
    print()

    choice = input("Choice: ").strip()

    interview_types = {
        "1": "technical",
        "2": "behavioral",
        "3": "leadership"
    }

    return interview_types.get(choice)
    
def main():
    load_dotenv()
    show_header()

    name = input("What's your name: ").strip()
    print()

    print(f"Nice to meet you {name}!")
    print("Let's start with your interview.")

    interview_type = choose_interview()
    while interview_type is None:
        print("Invalid choice. Please run the application and choose 1, 2, or 3.")
        print()
        interview_type = choose_interview()

    print()
    print(f"Starting {interview_type} interview...")
    print()
    
    # We define what evaluator we're going to use
    try:
        evaluator = create_evaluator()
    except (ValueError, RuntimeError) as error:
        print(f"Unable to initialize the evaluator: {error}")
        return
    
    service = InterviewService(evaluator)
    print(f"\nStarting {interview_type} interview...")

    session = run_interview(interview_type, service)
    show_report(session)
    
    print("\n" + "=" * 40)
    print("          INTERVIEW COMPLETE")
    print("=" * 40)
    
if __name__ == "__main__":
    main()