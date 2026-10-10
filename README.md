# AI Interview Coach

A Python command-line application for practicing job interviews and
improving English answers. The first phase supports technical,
behavioral, and leadership questions, evaluates each answer through a
configurable evaluator, and generates a summary report.

## 1. Python setup and running the project

### Prerequisites

-   Python 3.12 or newer is recommended for this project. The original
    development environment used Python 3.14.6.
-   VS Code or another editor.
-   An OpenAI API key only if you want to use the real AI evaluator.
    Mock mode does not require an API key or API credits.

### Open the project

Open the project root folder in your editor. The Python application
files are inside the `app/` directory.

Expected high-level structure:

``` text
ai-interview-coach/
├── app/
│   ├── main.py
│   ├── main_header.py
│   ├── questions.py
│   ├── run_interview.py
│   ├── interview_service.py
│   ├── models.py
│   ├── evaluator.py
│   ├── evaluator_factory.py
│   ├── mock_evaluator.py
│   ├── ai_evaluator.py
│   └── report.py
├── .env
└── .gitignore
```

The project also contains experimental repository and use-case modules.
They are not currently part of the main CLI execution path.

### Create and activate a virtual environment

Run these commands from the project root in PowerShell:

``` powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, you can invoke the environment's Python
directly instead:

``` powershell
.\.venv\Scripts\python.exe -m pip install --upgrade pip
```

Install the dependencies used by the application:

``` powershell
python -m pip install openai python-dotenv
```

If VS Code is being used, select `.venv\Scripts\python.exe` as the
Python interpreter.

### Configure environment variables

Create a `.env` file in the project root. Do not commit this file or
share it publicly.

For local development, start with mock mode:

``` dotenv
USE_MOCK_AI=true
```

With `USE_MOCK_AI=true`, the application uses `MockEvaluator`, which
returns predictable sample feedback without making an API request.

To use the real AI evaluator, configure:

``` dotenv
USE_MOCK_AI=false
OPENAI_API_KEY=replace_with_your_own_api_key
```

Use your own API key and keep it private. ChatGPT subscriptions and API
billing are separate; real API requests require an API account with
available billing/credits.

### Important entry-point check before running

In the version of `app/main.py` reviewed for this README, the bottom of
the file calls `testing_env()` instead of `main()`. The `testing_env()`
function prints an environment variable and should not be used as the
application entry point.

Before running the interview application, make sure the bottom of
`app/main.py` is:

``` python
if __name__ == "__main__":
    main()
```

Remove the temporary `testing_env()` function, especially its
environment-variable print statement. Never print or log API keys.

### Run the application

From the project root:

``` powershell
cd app
python main.py
```

The application should display its welcome header, ask for your name,
and prompt you to choose an interview type:

1.  Technical
2.  Behavioral
3.  Leadership

Answer each question when prompted. The evaluator provides feedback, and
the application displays a report at the end.

If you want to return to the project root afterward:

``` powershell
cd ..
```

### Common issues

-   **`ModuleNotFoundError`**: confirm that the virtual environment is
    active and that the selected Python interpreter is
    `.venv\Scripts\python.exe`. Reinstall `openai` and `python-dotenv`
    in that environment if necessary.
-   **`OPENAI_API_KEY is not configured`**: confirm that `.env` is in
    the project root and contains `OPENAI_API_KEY=...`; use
    `USE_MOCK_AI=true` if you do not need real AI.
-   **API quota or credit errors**: these are API-account billing/credit
    issues, not Python syntax errors. Switch back to `USE_MOCK_AI=true`
    while developing.
-   **Invalid interview selection**: select one of the displayed
    options.

------------------------------------------------------------------------

## 2. Phase 1 --- Python Interview Engine

### Goal

Build a complete command-line interview practice flow. A user chooses a
question category, answers questions one at a time, receives feedback,
and gets a summary report.

### How the first phase works

1.  **Start the application.** `main.py` displays the welcome header and
    collects the user's name.
2.  **Choose an interview type.** The user selects technical,
    behavioral, or leadership questions.
3.  **Create the evaluator.** `evaluator_factory.py` reads `USE_MOCK_AI`
    and chooses either `MockEvaluator` or `AIEvaluator`.
4.  **Load the questions.** `questions.py` stores the questions grouped
    by interview type.
5.  **Run the interview.** `run_interview.py` loops over the questions,
    displays each one, and collects the user's response.
6.  **Evaluate each answer.** The evaluator returns scores for grammar,
    vocabulary, clarity, fluency, and relevance, along with strengths,
    improvements, and a suggested better answer.
7.  **Build the session.** `models.py` defines the `Evaluation`,
    `Answer`, and `InterviewSession` data models. The interview flow
    stores each evaluated answer in the session.
8.  **Display feedback and the final report.** `run_interview.py` shows
    per-answer feedback, while `report.py` calculates and displays the
    overall and per-question scores.

### Main domain models

-   **`Evaluation`**: the scores and written feedback for one answer.
-   **`Answer`**: the interview question, the user's response, and its
    evaluation.
-   **`InterviewSession`**: the interview type and the collection of
    completed answers.

These models give the application a consistent structure for passing
data between modules instead of relying on unrelated dictionaries.

### Phase 1 definition of done

Phase 1 is complete when the application can:

-   Run a complete interview with mock evaluation and no API credits.
-   Support all three interview categories.
-   Store each response and its evaluation in an `InterviewSession`.
-   Show useful per-answer feedback and a final score report.
-   Handle invalid input and evaluation errors without exposing secrets.
-   Use the real AI evaluator when API configuration and credits are
    available.

------------------------------------------------------------------------

## 3. Architecture used in Phase 1

The project uses a small layered design with **separation of concerns**,
**dependency injection**, and a **Protocol-based evaluator contract**.
It borrows ideas from Hexagonal/Clean Architecture, but it is
intentionally not a full implementation of either architecture.

### Architecture diagram

``` mermaid
flowchart TD
    USER[User]
    MAIN[main.py<br/>Application entry point]
    FLOW[run_interview.py<br/>CLI interaction and interview loop]
    QUESTIONS[questions.py<br/>Question bank]
    MODELS[models.py<br/>Evaluation, Answer, InterviewSession]
    REPORT[report.py<br/>Score calculations and output]
    FACTORY[evaluator_factory.py<br/>Select implementation]
    PORT[evaluator.py<br/>Evaluator Protocol]
    MOCK[mock_evaluator.py<br/>Predictable mock feedback]
    AI[ai_evaluator.py<br/>OpenAI integration]

    USER --> MAIN
    MAIN --> FACTORY
    MAIN --> FLOW
    FLOW --> QUESTIONS
    FLOW --> EVALUATOR[Selected Evaluator]
    EVALUATOR -. contract described by .-> PORT
    PORT -. implemented by .-> MOCK
    PORT -. implemented by .-> AI
    FACTORY --> MOCK
    FACTORY --> AI
    FLOW --> MODELS
    FLOW --> REPORT
    REPORT --> MODELS
    SERVICE[interview_service.py<br/>Not currently wired into the live CLI flow]
    SERVICE -. intended to use .-> PORT
    SERVICE -. creates .-> MODELS
```

### Responsibilities and architectural reasoning

  -----------------------------------------------------------------------------
  Module                   Responsibility       Why it exists
  ------------------------ -------------------- -------------------------------
  `main.py`                Entry point and      Keeps application startup and
                           dependency wiring    object creation in one place.

  `run_interview.py`       User interaction and Owns the sequence of displaying
                           interview loop       questions, collecting
                                                responses, and showing
                                                feedback.

  `questions.py`           Static question bank Keeps question content separate
                                                from interview logic.

  `models.py`              Domain data          Gives evaluations, answers, and
                           structures           sessions consistent types.

  `evaluator.py`           `Evaluator` Protocol Defines the behavior any
                                                evaluator must provide:
                                                `evaluate(question, answer)`.

  `evaluator_factory.py`   Evaluator selection  Chooses mock or real AI
                                                implementation from
                                                configuration.

  `mock_evaluator.py`      Mock implementation  Makes development and testing
                                                possible without API calls or
                                                credits.

  `ai_evaluator.py`        Real AI integration  Calls the AI service and
                                                converts its response into an
                                                `Evaluation`.

  `interview_service.py`   Answer-processing    Represents the business
                           service              operation of evaluating one
                                                response and returning an
                                                `Answer`; it should be used
                                                consistently if wired into the
                                                interview flow.

  `report.py`              Reporting            Calculates scores and presents
                                                the session summary.
  -----------------------------------------------------------------------------

### Core principles

**Separation of concerns**

Each module should focus on a coherent responsibility. For example,
`report.py` should calculate and display results rather than make API
calls.

**Dependency injection**

The evaluator is created outside the code that uses it and passed in.
This makes it possible to switch between mock and real evaluation
without rewriting the interview workflow.

**Dependency inversion through a Protocol**

`Evaluator` describes the capability the application needs, not the
details of a specific AI provider. `MockEvaluator` and `AIEvaluator`
provide different implementations of that contract. Python's structural
typing means they do not have to inherit from the Protocol explicitly to
satisfy it.

**Domain modeling**

`Evaluation`, `Answer`, and `InterviewSession` represent the core
concepts of the application. These models make the data flow explicit
and easier to validate and test.

**Keep architecture proportional to the problem**

The project contains repository and use-case modules as architectural
experiments. They are not required for the current in-memory
command-line version, so do not add them to the execution flow until a
real feature---such as persistent session history---requires them.

### Current implementation note

The reviewed project contains both `run_interview.py` and
`interview_service.py`, and the service's batch-oriented
`run(interview_type, responses)` interface does not match the
interactive question-by-question flow in `run_interview.py`. The current
CLI flow calls the evaluator directly. Treat this as a known integration
inconsistency to resolve in code before claiming the service is part of
the live execution path. The diagram above illustrates the intended
conceptual roles, not a claim that every arrow is currently wired in the
code.

------------------------------------------------------------------------

## Suggested next milestone

Once Phase 1 runs consistently and its tests pass, Phase 2 can add audio
input/transcription and persistent session history. Keep the evaluator
contract and domain models stable where possible, and extend the
application only when the new requirements justify it.
