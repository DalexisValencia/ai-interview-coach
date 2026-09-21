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