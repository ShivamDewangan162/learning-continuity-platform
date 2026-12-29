# Learning Continuity & Reliability Platform

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://learning-continuity-platform2026.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white)]()
[![Streamlit](https://img.shields.io/badge/Framework-Streamlit-FF4B4B?logo=streamlit&logoColor=white)]()
[![Database](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)]()

An independent EdTech prototype designed to help students recover from recorded lecture playback and download issues while giving support teams the context needed to investigate and resolve them.

## The Problem

When a recorded lecture stops playing or a download fails, students often don't know what went wrong or what to try next. Support teams may also receive complaints without enough information to investigate.

I built this prototype to simplify the recovery experience and create a structured handoff between students and support teams.

## How It Works

```mermaid
flowchart TD
    A[Student reports an issue] --> B[Issue details captured]
    B --> C[Rule-based diagnostic engine]
    C --> D[Guided recovery recommendation]
    D --> E{Issue resolved?}
    E -->|Yes| F[Student confirms recovery]
    E -->|No| G[Support ticket created]
    G --> H[Support dashboard]
    H --> I[Support team updates ticket]
    I --> J[Resolution note recorded]
    J --> K[Case closed]
```

## Application Walkthrough

### 1. Student Issue Reporting

Students report playback or download problems by providing course, lecture, device and issue details.

![Student Issue Reporting](screenshots/01-student-issue-reporting.png)

### 2. Guided Recovery

The diagnostic engine evaluates the reported issue using predefined rules and provides a recommended recovery action. Students can confirm whether the issue was resolved or request further support.

![Guided Recovery](screenshots/02-guided-recovery.png)

### 3. Support Operations Dashboard

Support teams can monitor reported issues, view escalated tickets, track ticket statuses and record resolution notes. A resolution note is mandatory before a ticket can be marked as resolved.

![Support Dashboard](screenshots/03-support-dashboard.png)

## Key Features

- **Student Issue Reporting:** Structured capture of student, course, lecture, device and issue details.
- **Rule-Based Diagnostics:** Five diagnostic categories with corresponding recovery recommendations.
- **Guided Self-Service Recovery:** Students confirm whether the recommended action resolved their issue.
- **Support Ticket Escalation:** Unresolved issues generate uniquely identified support tickets.
- **Support Operations Dashboard:** Visibility into open, in-progress and resolved tickets.
- **Ticket Lifecycle Management:** Status updates, mandatory resolution notes and resolution timestamps.

## Product Metrics

**North Star Metric: Successful Learning Recovery Rate**

The percentage of eligible interruption reports resolved by students without human support.

A key guardrail is ensuring human support remains accessible whenever self-service recovery does not work.

## Technical Architecture

The prototype uses a lightweight, modular architecture:

- **Frontend:** Streamlit application with separate Student Portal and Support Dashboard views.
- **Application Logic:** Python-based rule engine for issue diagnosis and recovery recommendations.
- **Database:** SQLite for persistent storage of issues, diagnostics, recovery attempts and support tickets.
- **Data Processing:** Pandas for dashboard data presentation.
- **Testing:** Pytest for automated validation of diagnostic logic.

### Database Structure

The application uses four relational tables:

| Table | Purpose |
|---|---|
| `issues` | Stores student-reported issues |
| `diagnostics` | Stores diagnostic results and device information |
| `recovery_attempts` | Records recommended recovery actions |
| `support_tickets` | Tracks escalations and resolution details |

## Tech Stack

Python · Streamlit · SQLite · Pandas · Pytest

## Run Locally

Clone the repository:

```bash
git clone https://github.com/ShivamDewangan162/learning-continuity-platform.git
cd learning-continuity-platform
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

Run automated tests:

```bash
python -m pytest tests/test_recovery.py -v
```

## Testing

- Six automated diagnostic tests were developed and reported passing.
- Manual testing covered issue reporting, diagnostic recommendations, recovery confirmation, ticket escalation and support ticket resolution.
- Ticket resolution without a resolution note is blocked.

## Scope & Limitations

This is an independent functional prototype built to demonstrate product thinking, workflow design and technical execution.

- Diagnostic inputs are simulated; the application does not collect actual device telemetry.
- The diagnostic engine uses predefined rules rather than machine learning or AI.
- The application does not integrate with a live learning management system or video delivery platform.
- The prototype uses SQLite and does not claim production-scale deployment or real customer impact.

## Repository

[GitHub – Learning Continuity & Reliability Platform](https://github.com/ShivamDewangan162/learning-continuity-platform)