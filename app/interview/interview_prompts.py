from interview.interview_config import InterviewConfig

# When we created a function with initial underscore
# We are defining our function only for internal funtionality

# handles a reusable menu choice/input
def _ask_choice(prompt:str, options: list[str]) -> str:
    print(f"\n{prompt}")
    
    for index, option in enumerate(options, start=1):
        print(f"{index}. {option.title()}")
        
    while True:
        choice = input("Choose an option: ").strip()
        
        if choice.isdigit():
            index = int(choice)
            
            if 1 <= index <= len(options):
                return options[index - 1]
            
            print(f"Please enter a number between 1 and {len(options)}.")

# Validates numeric input
def _ask_question_count() -> int:
    while True:
        answer = input("\nHow many question would you like?").strip()
        
        try:
            count = int(answer)
        except ValueError:
            print("Please enter a valid whole number.")
        
        if count >= 1:
            return count
        
        print("The number of questions must be at least 1.")

# Coordinates the prompts and creates the configuration.
def ask_interview_config() -> InterviewConfig:
    category = _ask_choice(
        "choose an interview category",
        ["technical", "behavioral", "leadership"],
    )
    
    difficulty = _ask_choice(
        "Choose the difficulty level:",
        ["junior", "mid", "senior"],
    )
    
    question_count = _ask_question_count()
    
    return InterviewConfig(
        category,
        difficulty,
        question_count=question_count,
    )