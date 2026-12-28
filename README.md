

# Learning Continuity \& Reliability Platform



An independent product prototype exploring how EdTech platforms can help students recover from lecture playback and download failures while giving support teams better diagnostic context.



## 1. Product Context



Students who rely on recorded lectures need reliable access to learning content. When playback or downloads fail, students may be left uncertain about the cause, what to try next, or how to get help.



Publicly available EdPortal app reviews and release histories informed this product exploration. They surfaced user-reported concerns around video playback, downloads, and learning continuity.



This project translates those observations into a focused product hypothesis and a working prototype.



\*\*Disclaimer:\*\* This is an independent product concept inspired by publicly available information. It is not an official TechHand product, is not affiliated with TechHand, and does not integrate with its systems. All prototype data and diagnostic conditions are simulated.



## 2. Problem Statement



When a student's recorded lecture fails to play or download:



\- The student may not know why the interruption occurred.

\- Generic troubleshooting may not restore access.

\- Support teams may receive issues without sufficient device or failure context.

\- Unresolved interruptions can disrupt the student's learning journey.



## 3. Product Hypothesis



If students can report an interruption, receive contextual recovery guidance, confirm whether access has been restored, and escalate unresolved issues with structured diagnostics, then more reported interruptions may be resolved without human support and support teams may receive better-contextualised cases.



## 4. Target Users



\*\*Primary user — Student\*\*

\- Paid-course student consuming recorded lectures.

\- Experiences playback or download interruptions.

\- Needs clear recovery guidance and a reliable escalation path.



\*\*Secondary user — Support Executive\*\*

\- Reviews unresolved student issues.

\- Needs diagnostic context to investigate and resolve cases.

\- Tracks ticket status and resolution notes.


## 5. Product Screenshots

### Student Portal
![Student Portal](screenshots/student-portal.png)

### Diagnostic Result
![Diagnostic Result](screenshots/diagnostic-result.png)

### Support Dashboard
![Support Dashboard](screenshots/support-dashboard.png)

### Resolved Support Ticket
![Resolved Support Ticket](screenshots/resolved-ticket.png)

## 6. Product Workflow



1\. Student reports a playback or download issue.

2\. The prototype captures course, lecture, device, operating system, app version, and network information.

3\. A deterministic rules engine classifies the simulated failure condition.

4\. The student receives a recommended recovery action.

5\. The student confirms whether learning access has resumed.

6\. Unresolved issues are escalated into support tickets.

7\. Support executives inspect diagnostic details, update ticket status, and document resolution.



## 6. Key Features



### Student Portal

\- Playback and download issue reporting.

\- Structured diagnostic information capture.

\- Rule-based failure classification.

\- Guided recovery recommendations.

\- Student-confirmed recovery.

\- Escalation for unresolved issues.



### Support Dashboard

\- Overview of reported, recovered, and escalated issues.

\- Support case listing and inspection.

\- Ticket status management: Open, In Progress, Resolved.

\- Mandatory resolution note before closure.

\- Resolution timestamp tracking.



## 7. Product Metrics



\*\*North Star Metric: Successful Learning Recovery Rate\*\*



The proportion of eligible interruption reports that students confirm as resolved without human support.



Supporting metrics:



\- Escalation rate.

\- Median time to recovery or resolution.

\- Repeat failure rate.



Guardrail:



\- Ensure that the escalation path remains accessible and that self-service does not prevent students from reaching human support.



These are proposed product metrics. The prototype does not establish actual customer impact or production performance.



## 8. Product Decisions and Prioritisation



The MVP deliberately focuses on the recovery journey rather than rebuilding the underlying video infrastructure.



Included:

\- Student issue reporting.

\- Diagnostic context capture.

\- Deterministic recovery guidance.

\- Student confirmation.

\- Support escalation and ticket resolution.



Excluded from this prototype:

\- Real video streaming or hosting.

\- Actual device-level cache inspection or repair.

\- DRM and playback infrastructure changes.

\- Account/session recovery.

\- Native mobile or desktop applications.

\- Integration with TechHand systems.

\- AI chatbot or automated AI diagnosis.



## 9. Technology Stack



\- Python

\- Streamlit

\- SQLite

\- Pandas

\- Pytest



The application uses Streamlit for the user interface, SQLite for persistence, and a deterministic Python rules engine for simulated diagnostics.



## 10. Testing



The diagnostic engine has six automated unit tests covering:



\- Low device storage.

\- Unstable network.

\- Outdated application version.

\- Incomplete download.

\- Unclassified failure.

\- Diagnostic rule priority.



\*\*Automated test result: 6 passed.\*\*



Manual workflow checks covered student recovery, playback and download escalation, independent ticket management, mandatory resolution notes, and resolution timestamps.



## 11. Limitations



\- Diagnostic inputs are supplied by the user; the prototype does not inspect the actual device.

\- Recovery recommendations are deterministic and rule-based.

\- No real student, course, payment, video, or support system is connected.

\- Test records are simulated.

\- No production deployment, customer pilot, or measured business impact is claimed.



## 12. Running Locally



Clone the repository:



```bash

git clone <YOUR\_GITHUB\_REPOSITORY\_URL>

cd learning-continuity-platform

```



Install dependencies:



```bash

pip install -r requirements.txt

```



Start the application:



```bash

streamlit run app.py

```



Run automated tests:



```bash

python -m pytest tests/test\_recovery.py -v

```



The local SQLite database is created automatically when the application starts.



## 13. Project Objective



This project demonstrates an end-to-end product execution exercise: translating a user problem into a focused MVP, defining workflows and success metrics, implementing a functional prototype, testing key scenarios, and documenting product trade-offs and limitations.



