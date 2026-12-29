
# Learning Continuity & Reliability Platform
[ Live Demo](https://learning-continuity-platform2026.streamlit.app/)

An independent EdTech prototype built to help students recover from recorded lecture playback and download issues, while giving support teams better context to resolve them.

## The Problem

When a recorded lecture stops playing or a download fails, students often don't know what went wrong or what to try next. Support teams may also receive complaints without enough information to investigate.

I built this prototype to make that recovery process simpler.

## How It Works

## How It Works

```mermaid
flowchart TD
    subgraph Student["Student Portal (Self-Service)"]
        A["1. Report playback or download issue<br/>(Device, app version, network)"] --> B["2. Rule-based diagnostic engine<br/>(5 failure categories)"]
        B --> C["3. Guided recovery step"]
        C --> D{"Issue resolved?"}
        D -->|Yes| E["North Star: Self-service recovery confirmed"]
    end

    subgraph Support["Support Operations (Guardrail)"]
        D -->|No| F["4. Escalate with diagnostic context"]
        F --> G["5. Support dashboard triage"]
        G --> H["6. Record resolution notes & close case"]
    end

    style E fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    style D fill:#eff6ff,stroke:#3b82f6,color:#1d4ed8,stroke-width:2px
```



1. Students report a playback or download issue.
2. The app collects relevant details such as student ID, course, lecture and device information.
3. A rule-based diagnostic engine identifies the likely failure category.
4. Students receive a guided recovery recommendation based on the reported issue and diagnostic results.
5. If the issue persists, it is escalated to the support dashboard along with diagnostic details.
6. Support teams can review escalated cases, track their status and record resolution details.

## Key Features

- Student portal for reporting issues and following recovery steps.
- Five diagnostic categories with guided recommendations.
- Student confirmation of successful recovery.
- Support dashboard for case tracking and resolution.
- Mandatory resolution notes and timestamps.

## Product Metric

**North Star Metric: Successful Learning Recovery Rate**

The percentage of eligible interruption reports resolved by students without human support.

A key guardrail is keeping human support accessible whenever self-service does not work.

## Tech Stack

Python · Streamlit · SQLite · Pandas · Pytest

## Run Locally

```bash
git clone https://github.com/ShivamDewangan162/learning-continuity-platform.git
cd learning-continuity-platform
pip install -r requirements.txt
streamlit run app.py
```

Run tests:

```bash
python -m pytest tests/test_recovery.py -v
```

## Testing

- 6 automated tests passed.
- Manual checks covered recovery, escalation and support ticket resolution.

## Scope & Limitations

This is a functional prototype with simulated diagnostic inputs and test records. It does not inspect actual devices, connect to a live video platform or use AI for diagnosis. No production deployment or customer impact is claimed.
