# Task-Tracker
This task tracker is not an ordinary to do list. It is made for neurodivergent people who struggle with organization, executive dysfunction, getting started, and staying motivated to complete important things, whether it be in their personal life or academic life.


# To Do — AI-Powered Task Tracker

> An ADHD-friendly task management website that helps users decide what to do, how to get started, and celebrate their progress.

**Project status:** Early development — design and planning. Features described below are planned, not yet implemented.

## Project Overview

To Do is an AI-powered task management application designed to support individuals with ADHD who experience difficulties with task prioritization, task initiation, and executive functioning.

Rather than requiring users to organize their entire workload independently, the application will use a multi-agent AI system to generate manageable daily to-do lists and break overwhelming tasks into smaller, actionable steps.

The website will also incorporate a pastel floral interface, visual progress indicators, and completion animations to encourage progress without penalizing users for unfinished tasks.

## Project Objectives

- Reduce cognitive overload when managing multiple tasks.
- Generate daily plans based on deadlines, importance, estimated duration, and user availability.
- Help users initiate tasks by generating smaller, actionable subtasks.
- Provide positive reinforcement through visual progress and animations.
- Give users control over their tasks, priorities, and AI-generated recommendations.

## Planned Features

### Task Management

- [ ] Create, edit, delete, and complete tasks.
- [ ] Create custom task categories (e.g., School, Home, Other).
- [ ] Assign importance ratings from 1 to 5.
- [ ] Assign optional due dates and estimated durations.
- [ ] View completed tasks and category progress.

### Artificial Intelligence

- [ ] Implement a task prioritization algorithm using urgency and importance.
- [ ] Implement the Daily Planning Agent.
- [ ] Implement the Task Breakdown Agent.
- [ ] Generate daily plans based on available time and user preferences.
- [ ] Allow users to request additional task breakdowns.
- [ ] Validate AI outputs and allow users to edit or reject recommendations.
- [ ] Flag urgent tasks that cannot fit into the daily plan.

### User Interface and Rewards

- [x] Create initial visual mockups for the landing page, dashboard, and task creation page.
- [ ] Implement the landing page, dashboard, and task creation form.
- [ ] Implement the daily planning and completed tasks pages.
- [ ] Display dynamic task completion percentages.
- [ ] Play a small floral animation after completing an individual task.
- [ ] Play a larger animation after completing all tasks scheduled for today in a category.
- [ ] Provide an option to disable animations or reduce motion.

## AI Agent Architecture

The planned system consists of two AI agents, supported by a deterministic prioritization algorithm and backend validation.

### Agent 1: Daily Planning Agent

**Purpose:** Help users determine which tasks to focus on today.

**Inputs:**
- Incomplete tasks and their unique IDs
- Due dates and importance ratings
- Calculated priority scores
- Estimated task durations
- Available time and optional energy level

**Outputs:**
- An ordered daily to-do list
- Suggested work sessions and estimated durations
- Optional or deferred tasks
- Warnings about deadlines that may not fit into the available time

The agent will aim to create a realistic workload instead of requiring the user to complete their entire backlog. The backend will validate task IDs, time constraints, and other required output fields.

### Agent 2: Task Breakdown Agent

**Purpose:** Help users start complex or overwhelming tasks.

**Inputs:**
- Task ID, title, and optional description
- Estimated duration, if available
- Requested level of detail

**Outputs:**
- Ordered, actionable subtasks associated with the original task
- Suggested durations when appropriate

For example, the task "Clean bedroom" could be decomposed into picking up trash, gathering dirty clothes, clearing the desk, making the bed, and vacuuming.

Users will be able to review, edit, or request smaller steps before saving the breakdown.

### Planned System Workflow

```mermaid
flowchart TD
    A[User creates tasks] --> B[Task database]
    B --> C[Prioritization algorithm]
    C --> D[Daily Planning Agent]
    D --> E[Backend validates daily plan]
    E --> F[Daily to-do list]
    F --> G[Task Breakdown Agent]
    G --> H[Validate and review subtasks]
    H --> F
    F --> I[User completes tasks]
    I --> J[Update completion status]
    J --> K[Frontend reward animation]
    J --> B
```

## Task Prioritization

The initial proposed scoring algorithm combines urgency and importance on a scale of 1–5:

```text
Priority = (0.6 × Urgency) + (0.4 × Importance)
```

| Time until due | Urgency score |
| --- | ---: |
| Overdue or due today | 5 |
| 1 day | 4 |
| 2–3 days | 3 |
| 4–7 days | 2 |
| More than 7 days or no due date | 1 |

These weights and thresholds are preliminary and may change after testing. Hard deadlines will need additional safeguards. The AI agent will consider the resulting scores alongside task duration and user availability when proposing a daily plan.

## Technology Stack

The following technologies are proposed and may change during development.

| Component | Technology |
| --- | --- |
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, Flask |
| Database | SQLite |
| AI agents | Python and an LLM API (provider/model TBD) |
| Testing | pytest |
| Version control | Git and GitHub |
| Development environment | Visual Studio Code |

## Planned Repository Structure

The following is a target structure, not a list of files that currently exist.

```text
ADHD-Task-Tracker/
├── agents/
│   ├── planning_agent.py
│   └── breakdown_agent.py
├── docs/
│   ├── Software_Design_Document.docx
│   └── UI_Templates.pdf
├── static/
│   ├── images/
│   ├── style.css
│   └── animations.js
├── templates/
│   ├── index.html
│   ├── dashboard.html
│   ├── create_task.html
│   ├── daily_plan.html
│   └── completed_tasks.html
├── tests/
├── models.py
├── prioritization.py
├── database.py
├── main.py
├── app.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Local Installation and Setup

**Setup status:** The application is not yet runnable. This section will be updated with verified requirements and commands as development progresses.

### Prerequisites

- Python (supported version TBD)
- Git
- An AI API key, if required by the selected provider (not needed for initial non-AI development)

### 1. Clone the repository

```bash
git clone <repository-url>
cd <repository-folder>
```

Replace the placeholders with the actual GitHub URL and repository folder name.

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it using the command appropriate for your operating system.

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```bat
.venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source .venv/bin/activate
```

### 3. Install dependencies (once requirements.txt is populated)

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables (planned)

Once AI integration is implemented, copy `.env.example` to `.env` and supply the required API credentials locally. The exact variable names will be documented when an AI provider is selected.

Never commit `.env`, API keys, or personal task data to the repository. Only placeholder values should appear in `.env.example`.

### 5. Initialize the database (TBD)

Database initialization instructions will be added once the database schema is implemented.

### 6. Run the application (planned)

The initial terminal prototype is expected to use:

```bash
python main.py
```

The planned Flask development server will use:

```bash
python -m flask --app app run
```

Once implemented, the website is expected to be accessible locally at `http://127.0.0.1:5000`. These commands will be verified before submission.

## Testing and Evaluation

The project will evaluate both conventional software functionality and AI-generated outputs.

| Component | Planned evaluation |
| --- | --- |
| Prioritization | Correct scoring, ordering, overdue tasks, and missing due dates |
| Daily Planning Agent | Valid task IDs, deadline awareness, realistic time budget, no completed or invented tasks |
| Task Breakdown Agent | Relevant, actionable, ordered subtasks without invented requirements |
| Database | Correct task storage, retrieval, updates, and completion status |
| User interface | Form validation, navigation, progress indicators, and accessibility |
| Reward system | Correct animation for completion events; no duplicate rewards for repeated requests |

Once pytest and tests are installed, the planned test command is:

```bash
python -m pytest -v
```

AI evaluation will use representative mock tasks and compare agent-generated plans against a prioritization-only baseline. Tests will use mocked AI responses where possible to avoid requiring paid API access for routine testing.

## Development Roadmap

- [x] Define the project concept and initial objectives.
- [x] Design initial UI mockups.
- [ ] Define task and subtask data models.
- [ ] Implement and test the prioritization algorithm.
- [ ] Implement the Daily Planning Agent.
- [ ] Implement the Task Breakdown Agent.
- [ ] Integrate and validate both agents in a terminal prototype.
- [ ] Implement persistent database storage.
- [ ] Implement the Flask backend.
- [ ] Build the website from the UI mockups.
- [ ] Implement completion animations.
- [ ] Conduct integration testing and AI evaluation.
- [ ] Finalize setup instructions and project documentation.

## Accessibility and Privacy

The application will aim to support accessible navigation, readable text, adjustable animations, and manageable task displays. Users should be able to modify AI suggestions without penalty. Unfinished tasks will not result in lost rewards.

If an external AI API is used, only the task information necessary for planning will be sent to it. Users should avoid entering sensitive personal information. API credentials will be kept on the backend. The application is a productivity tool, not a medical treatment or diagnostic service.

## Future Improvements

Possible extensions outside the initial project scope include:

- A persistent virtual garden that grows with completed tasks.
- A Brain Dump Agent that converts unstructured thoughts into tasks.
- Adaptive daily replanning when availability changes.
- Calendar integration and reminders.
- Optional productivity insights.

## Project Documentation

Design documents and UI mockups will be maintained in the `docs/` directory. This README will be updated throughout development to reflect the actual implementation, verified setup instructions, and completed features.

## Author

Developed as an artificial intelligence project.

<!-- Add author name, course, and semester as appropriate. -->
