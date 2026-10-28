from dotenv import load_dotenv

from evaluation.evaluator_factory import create_evaluator
from interview.interview_service import InterviewService
from interview.interview_prompts import ask_interview_config
from main_header import show_header
from interview.run_interview import run_interview
from reports.report import show_report
from history.json_session_repository import JsonSessionRepository
from use_cases.view_interview_history import get_interview_history

def show_interview_history() -> None:
    repository = JsonSessionRepository()
    
    try:
        sessions = get_interview_history(repository)
    except (osError, RuntimeError) as error:
        print(f"\nUnable to load interview history: {error}")
        return
    
    if not sessions:
        print("\nNo interview history found. Complete an interview first.")
        return
    
    print("\nYOUR INTERVIEW HISTORY")
    print("=" * 40)
    
    for index, session in enumerate(sessions, start=1):
        print(
            f"{index}. {session.interview_type.title()} interview "
            f"- {len(session.answers)} question(s)"
        )
        
    print("0. return to the main menu")
    
    while True:
        choice = input("\nSelect an interview to review: ").strip()
        
        if choice == "0":
            return
        
        if not choice.isdigit():
            print("Please enter a valid number")
            return
        
        selected_index = int(choice) - 1
        
        if 0 <= selected_index < len(sessions):
            show_report(sessions[selected_index])
            return
        
        print("Selection out of range. Please try again.")

def choose_main_action() -> str:
    print("\nMAIN MENU")
    print("1. Start a new interview")
    print("2. View interview history")
    print("0. Exit")
    
    while True:
        choice = input("\nChoose an option: ").strip()
        
        if choice in {"0", "1", "2"}:
            return choice

        print("Invalid choice. Enter 0, 1, or 2.")
        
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
    
    while True:
        action = choose_main_action()
        
        if action == "0":
            print("\nGoodbye!")
            return
        
        if action == "2":
           show_interview_history()
           continue
       
        # We define what evaluator we're going to use
        try:
            evaluator = create_evaluator()
        except (ValueError, RuntimeError) as error:
            print(f"Unable to initialize the evaluator: {error}")
            return
    
        service = InterviewService(evaluator)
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