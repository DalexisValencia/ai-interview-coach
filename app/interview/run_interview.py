from pathlib import Path

from audio.audio_recorder import AudioRecorder
from audio.whisper_transcriber import WhisperTranscriber
from interview.interview_service import InterviewService
from interview.models import InterviewSession
from interview.interview_config import InterviewConfig
from interview.question_selector import QuestionSelector

def _show_feedback(answer) -> None:
    evaluation = answer.evaluation
    
    print()
    print("AI FEEDBACK")
    print("-" * 40)
    print(f"Grammar:       {evaluation.grammar}/10")
    print(f"Vocabulary:    {evaluation.vocabulary}/10")
    print(f"Clarity:       {evaluation.clarity}/10")
    print(f"Fluency:       {evaluation.fluency}/10")
    print(f"Relevance:     {evaluation.relevance}/10")
    
    print("\nStrengths:")
    for strength in evaluation.strengths:
        print(f"- {strength}")

    print("\nAreas to improve:")
    for improvement in evaluation.improvements:
        print(f"- {improvement}")

    print("\nA more natural answer:")
    print(evaluation.better_answer)
    print("-" * 40)
    
def _get_response(
        transcriber: WhisperTranscriber,
    ) -> str:
    while True:
        print("\nHow would you like to answer?")
        print("1. Type your answer")
        print("2. Use an audio recording")
        
        choice = input("Choose an option (1 or 2): ").strip()
        
        if choice == "1":
            response = input("> ").strip()
            
            if response:
                return response
            
            print("Your answer cannot be empty")
            
        elif choice == "2":
            recorder = AudioRecorder()
            audio_path: Path | None = None
            
            try:
                audio_path = recorder.record()
                print("Transcribing your answer...")
                response = transcriber.transcribe(audio_path)
                
                print(f"\nTranscript: {response}")
                return response
            
            finally:
                if audio_path is not None:
                    audio_path.unlink(missing_ok=True) # We remove the temp audio file
        else:
            print("Invalid option. Please choose 1 or 2.")

def run_interview(
    config: InterviewConfig,
    service: InterviewService,
) -> InterviewSession:
    
    selector = QuestionSelector()
    
    try: 
        questions = selector.select(config)
    except ValueError as error:
        print(f"\nUnable to start the interview {error}")
        return InterviewSession(
            interview_type=config.category,
            answers=[],
        )
    
    session = InterviewSession(
        interview_type= config.category,
        answers=[]
    )
    
    transcriber = WhisperTranscriber()
    
    for index, question in enumerate(questions, start=1): #enumerate: Convert a tuple in a number
            print()
            print(f"Question {index}/{len(questions)}") #Len: return the number of item in a list
            print()
            print(f'"{question.text}"')
    
            response = _get_response(transcriber)
            
            try:
                print("\nEvaluating your answer...")
                answer = service.process_answers(
                    question.text,
                    response
                )
            except (RuntimeError, OSError) as error:
                print(f"\nInterview step failed: {error}")
                print(
                    "The interview will end with the answers "
                    "completed so far."
                )
                return session
    
            session.answers.append(answer)
            _show_feedback(answer)
    
    
    """
    if interview_type not in QUESTIONS:
        raise ValueError(
            f"Unknown interview type: {interview_type}"
        )
    
    questions = QUESTIONS[interview_type]
    
    if questions is None:
        raise ValueError(
            f"Unknown interview type: {interview_type}"
        )
    
    session = InterviewSession(
        interview_type=interview_type,
        answers=[]
    )
    
    
    
    
    """

    return session