# Learning Continuity & Reliability Platform

[Live Demo](https://learning-continuity-platform2026.streamlit.app/) | [GitHub Repository](https://github.com/ShivamDewangan162/learning-continuity-platform)

An independent EdTech prototype that helps students recover from recorded lecture playback and download issues while enabling support teams to manage escalations.

## Problem

Students often lack guidance when recorded lectures fail to play or download. Support teams receive complaints without sufficient diagnostic context.

## How It Works

```mermaid
flowchart TD
    A[Student reports issue] --> B[Rule-based diagnosis]
    B --> C[Guided recovery]
    C --> D{Resolved?}
    D -->|Yes| E[Student confirms recovery]
    D -->|No| F[Support ticket created]
    F --> G[Support dashboard]
    G --> H[Track and resolve ticket]
```

## Application Walkthrough

**1. Student Issue Reporting**

![Student Issue Reporting](screenshots/01-student-issue-reporting.png)

**2. Guided Recovery**

![Guided Recovery](screenshots/02-guided-recovery.png)

**3. Support Dashboard**

![Support Dashboard](screenshots/03-support-dashboard.png)

## Key Features

- Structured issue reporting and rule-based diagnostics.
- Guided recovery with student confirmation.
- Automatic support ticket creation for unresolved issues.
- Support dashboard with ticket tracking and resolution notes.

## Key Product Decisions

- **Rules over AI:** Predictable, explainable diagnostics for a limited set of failure categories.
- **Student-confirmed recovery:** Avoids treating recommendations as successful outcomes.
- **Structured escalation:** Preserves issue and diagnostic context for support teams.
- **Lightweight MVP:** Streamlit and SQLite enabled rapid workflow validation.

## Product Metric

**North Star:** Student-Confirmed Learning Recovery Rate — the percentage of eligible interruption reports resolved without human support.

## Tech Stack

Python · Streamlit · SQLite · Pandas · Pytest

## Testing

- Six automated diagnostic tests reported passing.
- Manual validation of reporting, recovery, escalation and ticket resolution.

## Run Locally

```bash
git clone https://github.com/ShivamDewangan162/learning-continuity-platform.git
cd learning-continuity-platform
pip install -r requirements.txt
streamlit run app.py
```

## Limitations

Independent prototype with simulated diagnostic inputs. No actual device telemetry, live EdTech integrations or production-scale deployment.
