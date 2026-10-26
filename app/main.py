from dotenv import load_dotenv

from evaluation.evaluator_factory import create_evaluator
from interview.interview_service import InterviewService
from interview.interview_prompts import ask_interview_config
from main_header import show_header
from interview.run_interview import run_interview
from reports.report import show_report
from history.json_session_repository import JsonSessionRepository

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
    
def main() -> None:
    load_dotenv()
    show_header()

    name = input("What's your name: ").strip()
    print()

    print(f"Nice to meet you {name}!")
    print("Let's start with your interview.")
    """
    interview_type = choose_interview()
    while interview_type is None:
        print("Invalid choice. Please run the application and choose 1, 2, or 3.")
        print()
        interview_type = choose_interview()

    print()
    print(f"Starting {interview_type} interview...")
    print()
    """
    
    # We define what evaluator we're going to use
    try:
        evaluator = create_evaluator()
    except (ValueError, RuntimeError) as error:
        print(f"Unable to initialize the evaluator: {error}")
        return
    
    service = InterviewService(evaluator)
    # print(f"\nStarting {interview_type} interview...")
    
    config = ask_interview_config()
    session = run_interview(config, service)
    
    show_report(session)
    
    if session.answers:
        try:
            repository = JsonSessionRepository()
            repository.save(session)
            print("\n Interview session saved succesfully.")
        except (OSError, RuntimeError) as error:
            print(f"\n Unable to save interview history: {error}")
    
    print("\n" + "=" * 40)
    print("          INTERVIEW COMPLETE")
    print("=" * 40)
    
if __name__ == "__main__":
    main()