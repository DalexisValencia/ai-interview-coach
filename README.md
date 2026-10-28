# AI Interview Coach

A Python command-line application for practicing job interviews, improving spoken English, and reviewing performance over time. The current version supports configurable interview sessions, local audio transcription, AI or mock evaluation, feedback reports, and persistent interview history.

## Features

- **Interview configuration:** choose a technical, behavioral, or leadership interview, select a difficulty level (junior, mid, or senior), and configure the number of questions available in the question bank.
- **Answer evaluation:** assess grammar, vocabulary, clarity, fluency, and relevance; receive strengths, improvement suggestions, and a stronger sample answer.
- **AI and mock modes:** switch between the real AI evaluator and predictable mock feedback using an environment variable.
- **Audio transcription:** transcribe recorded English answers locally with `faster-whisper`, configured for CPU use and limited memory.
- **Session reports:** review answer-level feedback and an overall summary.
- **Persistent history:** save completed sessions as JSON, list previous interviews, and reopen a saved report.
- **Automated tests:** test important behavior with Python's built-in `unittest` framework.

> **Current limitation:** the question bank is still small. The requested number of questions cannot exceed the number of questions available for the selected category and difficulty until the bank is expanded.

## Requirements

- Python 3.12 or newer (the development environment used Python 3.14.6).
- Windows PowerShell instructions are shown below; adapt activation commands for your operating system.
- An OpenAI API key and available API billing/credits only when using the real AI evaluator.
- Audio transcription dependencies and a compatible local model when using the audio feature.

## Setup

Run these commands from the project root:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install openai python-dotenv faster-whisper
```

Install any additional packages listed in your project's dependency file, if present. In VS Code, select `.venv\Scripts\python.exe` as the interpreter.

### Environment configuration

Create a `.env` file in the project root. Keep it private and do not commit it.

For local development without API usage:

```dotenv
USE_MOCK_AI=true
```

For real AI evaluation:

```dotenv
USE_MOCK_AI=false
OPENAI_API_KEY=replace_with_your_own_api_key
```

Mock mode does not require an API key or API credits. A ChatGPT subscription and OpenAI API billing are separate.

## Run the application

From the project root, run:

```powershell
$env:PYTHONPATH = "app"
python app/main.py
```

The main menu lets you start a new interview, view saved interview history, or exit. During a new interview, follow the prompts to choose the interview configuration and answer each question. At the end, the application displays a report and saves the session when it contains answers.

### Run tests

From the project root, use the project's `unittest` test suite:

```powershell
$env:PYTHONPATH = "app"
python -m unittest discover -s tests -v
```

## Application workflow

This diagram describes the main user-facing flow and the supporting services. Mermaid diagrams are rendered automatically by GitHub when viewed in a Markdown README.

```mermaid
flowchart TD
    U([User]) --> M[app/main.py]
    M --> MENU{Main menu}
    MENU -->|Start interview| CFG[Configure category, difficulty, and question count]
    CFG --> FACTORY[Create evaluator]
    FACTORY --> MODE{Evaluation mode}
    MODE -->|Mock| MOCK[Mock evaluator]
    MODE -->|AI| AI[AI evaluator / OpenAI API]
    MOCK --> LOOP[Run interview]
    AI --> LOOP
    LOOP --> Q[Select and display question]
    Q --> A[User answers by text or audio]
    A --> TRANSCRIBE{Audio input?}
    TRANSCRIBE -->|Yes| WHISPER[Local faster-whisper transcription]
    TRANSCRIBE -->|No| RESPONSE[Answer text]
    WHISPER --> RESPONSE
    RESPONSE --> EVAL[Evaluate answer]
    EVAL --> FEEDBACK[Scores, strengths, improvements, better answer]
    FEEDBACK --> MORE{More questions?}
    MORE -->|Yes| Q
    MORE -->|No| SESSION[Build InterviewSession]
    SESSION --> REPORT[Display final report]
    REPORT --> SAVE[Save session to JSON history]
    SAVE --> MENU
    MENU -->|View history| HISTORY[Load saved sessions]
    HISTORY --> SELECT[Choose a past interview]
    SELECT --> REPORT
    MENU -->|Exit| END([Exit])
```

## Project structure

The project uses feature-oriented modules to keep related behavior together. The names below describe the current organization at a high level; check the repository for the exact files in your working copy.

```text
ai-interview-coach/
├── app/
│   ├── main.py
│   ├── audio/             # Audio recording/transcription
│   ├── evaluation/        # Evaluator contract, factory, mock and AI adapters
│   ├── history/           # Session repository and JSON persistence
│   ├── interview/         # Models, question bank, prompts and interview flow
│   ├── reports/            # Interview report presentation
│   └── use_cases/          # Application use cases, including history retrieval
├── data/                   # Persisted interview sessions (created at runtime)
├── tests/                  # unittest suite
├── .env                    # Local configuration; do not commit
└── README.md
```

## Architecture and design principles

The project applies selected ideas from Clean/Hexagonal Architecture without trying to implement every pattern prematurely.

- **Separation of concerns:** interview interaction, evaluation, transcription, persistence, and reporting live in separate modules.
- **Dependency inversion:** the application depends on evaluator behavior defined by a contract rather than being tightly coupled to one AI provider.
- **Factory pattern:** the evaluator factory selects the mock or real AI implementation based on configuration.
- **Dependency injection:** services receive their dependencies rather than constructing every dependency internally.
- **Repository pattern:** `SessionRepository` defines the persistence operations, while `JsonSessionRepository` stores and retrieves sessions as JSON.
- **Use cases:** application actions such as retrieving interview history are represented separately from CLI input/output.
- **Domain models:** `Evaluation`, `Answer`, and `InterviewSession` represent evaluation feedback, one answer, and a complete session.
- **Testability:** mock evaluation and temporary files make it possible to test behavior without requiring live API calls or modifying real session history.

## Evaluation data

Each evaluated answer includes scores for:

- Grammar
- Vocabulary
- Clarity
- Fluency
- Relevance

It also includes strengths, improvement suggestions, and a suggested stronger answer. A session groups the questions, responses, and evaluations so that the same information can be displayed immediately or reloaded from history later.

## Audio transcription notes

The local transcription setup is intended for a Windows computer with limited memory and CPU-only or integrated graphics. The current lightweight configuration uses the `tiny.en` model, CPU inference, `int8` compute, a small number of CPU threads, and voice-activity detection. Transcription quality and speed depend on the recording quality and hardware. Audio transcription produces text; it should not be treated as a definitive or fully automated pronunciation assessment.

## Known limitations

- The question bank needs more questions per category and difficulty to support longer interviews consistently.
- Mock evaluation is for development and predictable testing; it is not a substitute for meaningful AI feedback.
- AI evaluation requires a valid API key and available API billing/credits.
- Local speech recognition may mishear words, accents, or noisy recordings; review transcripts when accuracy matters.
- This is currently a command-line application. A React/TypeScript interface is a possible future phase, not part of the current implementation.

## Suggested roadmap

The current milestone is complete enough to pause feature development and consolidate the project. When you resume, prioritize in this order:

1. **Documentation and repository hygiene:** keep setup instructions, architecture, and diagrams synchronized with the code; add a dependency file if the project does not already have one.
2. **Question-bank coverage:** add and review more questions across categories and difficulty levels.
3. **Quality and resilience:** expand tests around malformed history data, evaluator failures, and transcription failures; keep error messages actionable without leaking secrets.
4. **Performance analytics:** summarize scores across saved sessions and surface recurring strengths and improvement areas.
5. **Frontend:** once the Python workflow and application boundaries are stable, build a React/TypeScript interface that uses the same use cases and domain concepts.

Avoid adding architecture for its own sake. Build the next feature when it solves a clear user problem.
