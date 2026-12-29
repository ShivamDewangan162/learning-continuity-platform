
import streamlit as st
import pandas as pd

from database import initialize_database, get_connection
from src.recovery import diagnose_issue


# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Learning Continuity Platform",
    page_icon="📚",
    layout="wide"
)

initialize_database()

# Front-end Design

st.markdown("""

<style>
    .stApp {
        background: linear-gradient(135deg, #0B1424, #101F35);
        color: #E6EDF7;
    }

    h1, h2, h3 {
        color: #F1F6FF;
    }

    p, label, .stMarkdown {
        color: #C7D5E8;
    }

    div.stButton > button {
        background-color: #17263B;
        color: #E6EDF7;
        border: 1px solid #294666;
        border-radius: 10px;
        min-height: 45px;
        font-weight: 600;
    }

    div.stButton > button[kind="primary"] {
        background-color: #2563A6;
        color: white;
        border: 1px solid #4DA3FF;
    }

    div.stButton > button:hover {
        border-color: #4DA3FF;
        color: white;
    }

    [data-testid="stForm"] {
        background-color: #17263B;
        padding: 22px;
        border-radius: 14px;
        border: 1px solid #294666;
    }

    [data-testid="stMetric"] {
        background-color: #17263B;
        padding: 16px;
        border-radius: 12px;
        border: 1px solid #294666;
    }

    /* Use available horizontal space */
.block-container {
    max-width: 1500px;
    padding-top: 2rem;
    padding-left: 3rem;
    padding-right: 3rem;
}

/* Make forms and content use available width */
[data-testid="stForm"],
[data-testid="stDataFrame"],
[data-testid="stTable"] {
    width: 100%;
}

/* Improve column spacing */
[data-testid="stHorizontalBlock"] {
    gap: 1.5rem;
}
</style>
""", unsafe_allow_html=True)
# --------------------------------------------------
# 2. SIDEBAR NAVIGATION
# --------------------------------------------------

st.title("Learning Continuity Platform")
st.caption("Learning access and support management")

if "page" not in st.session_state:
    st.session_state.page = "Student Portal"

col1, col2 = st.columns(2)

with col1:
    if st.button(
        "🎓 Student Portal",
        use_container_width=True,
        type="primary" if st.session_state.page == "Student Portal" else "secondary"
    ):
        st.session_state.page = "Student Portal"

with col2:
    if st.button(
        "🎧 Support Dashboard",
        use_container_width=True,
        type="primary" if st.session_state.page == "Support Dashboard" else "secondary"
    ):
        st.session_state.page = "Support Dashboard"

page = st.session_state.page

st.divider()

# --------------------------------------------------
# 3. STUDENT PORTAL
# --------------------------------------------------
submitted = False

if page == "Student Portal":

    # Persistent escalation confirmation
    if st.session_state.get("escalation_confirmation"):

        ticket_id = st.session_state.escalation_confirmation

        st.success(
            f"Your issue has been escalated successfully. "
            f"Your support ticket ID is #{ticket_id}."
        )

        if st.button("Dismiss confirmation"):
            del st.session_state["escalation_confirmation"]
            st.rerun()

    # Persistent recovery confirmation
    if st.session_state.get("recovery_confirmation"):

        st.success(
            "Great! Your learning access has been restored."
        )

        if st.button("Dismiss recovery message"):
            del st.session_state["recovery_confirmation"]
            st.rerun()

    st.header("Student Learning Support")

    st.write(
        "Report a lecture playback or download problem "
        "and get guided recovery assistance."
    )

    # ----------------------------------------------
    # STUDENT ISSUE FORM
    # ----------------------------------------------

    with st.form("issue_form"):
        
        col1, col2 = st.columns(2, gap="large")

    # LEFT COLUMN — COURSE INFORMATION
        with col1:
            st.subheader("1. Course Information")

            student_id = st.text_input(
                "Student ID",
                value="STU001"
            )

            course_id = st.text_input(
                "Course ID",
                value="CAT2027"
            )

            lecture_id = st.text_input(
                "Lecture ID",
                value="LECT001"
            )

    # RIGHT COLUMN — DEVICE INFORMATION
        with col2:
            st.subheader("2. Device Information")

            device = st.selectbox(
                "Device platform",
                ["Android", "iOS", "Windows", "macOS", "Other"]
            )

            issue_options = {
                "Video is not playing": "playback",
                "Video keeps buffering": "playback",
                "Download failed": "download",
                "Downloaded lecture is not opening": "download",
                "Audio or video quality issue": "playback",
                "Other": "other"
            }

            issue_description = st.selectbox(
                "What went wrong?",
                list(issue_options.keys())
            )

            issue_type = issue_options[issue_description]

    # FULL WIDTH — ADDITIONAL DETAILS
        st.divider()

        st.subheader("3. Issue Description")

        description = st.text_area(
            "Additional details (optional)",
            placeholder="Describe what happened while accessing the lecture...",
            height=100
        )

        submitted = st.form_submit_button(
            "Submit Issue & Run Diagnostics",
            type="primary",
            use_container_width=True
        )


# ----------------------------------------------
# PROCESS SUBMISSION
# ----------------------------------------------
if submitted:

    if (
        not student_id.strip()
        or not course_id.strip()
        or not lecture_id.strip()
    ):
        st.error(
            "Student ID, Course ID and Lecture ID are required."
        )

    else:

        # Simulated diagnostic signals for this prototype.
        # These are not collected from the student's device.
        diagnostic_input = {
            "storage_low": False,
            "network_stable": True,
            "app_version": "1.0.0",
            "minimum_app_version": "1.0.0",
            "download_complete": issue_type != "download"
        }

        result = diagnose_issue(
            issue_type,
            diagnostic_input,
            issue_description
        )

        conn = get_connection()

        try:
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO issues (
                    student_id,
                    course_id,
                    lecture_id,
                    issue_type,
                    description
                )
                VALUES (?, ?, ?, ?, ?)
            """, (
                student_id.strip(),
                course_id.strip(),
                lecture_id.strip(),
                issue_type,
                f"{issue_description}. {description.strip()}".strip()
            ))

            issue_id = cursor.lastrowid

            cursor.execute("""
                INSERT INTO diagnostics (
                    issue_id,
                    device,
                    os_version,
                    app_version,
                    network_type,
                    failure_category
                )
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                issue_id,
                device,
                "Not captured",
                "Not captured",
                "Not captured",
                result["failure_category"]
            ))

            cursor.execute("""
                INSERT INTO recovery_attempts (
                    issue_id,
                    recommended_action,
                    outcome
                )
                VALUES (?, ?, ?)
            """, (
                issue_id,
                result["recommended_action"],
                "recommended"
            ))

            conn.commit()

            st.session_state.active_issue_id = issue_id
            st.session_state.diagnostic_result = result
            st.session_state.issue_reported = True

            st.session_state.pop(
                "escalation_confirmation", None
            )
            st.session_state.pop(
                "recovery_confirmation", None
            )

        except Exception as e:
            conn.rollback()
            st.error(f"Unable to save issue: {e}")

        finally:
            conn.close()

# ----------------------------------------------
# DISPLAY DIAGNOSTIC RESULT
# ----------------------------------------------

if page == "Student Portal" and st.session_state.get("issue_reported", False):

    result = st.session_state.diagnostic_result

    st.divider()
    st.subheader("3. Diagnostic Results")

    st.success("Your issue has been successfully analysed.")

    st.markdown("### Identified Issue")
    category = result["failure_category"]

    if category == "unclassified_failure":
        st.write("Playback issue — cause not determined")
    else:
        st.write(category.replace("_", " ").title())

    st.markdown("### Recommended Recovery Action")
    st.info(result["recommended_action"])

    st.markdown("### Was your issue resolved?")

    recovery_confirmation = st.radio(
        "Please confirm:",
        ["Yes, the issue is resolved", "No, I still need help"],
        key="recovery_confirmation"
    )

    if st.button("Confirm Recovery Status", type="primary"):

        if recovery_confirmation == "Yes, the issue is resolved":
            st.success("Great! Your learning access has been restored.")

        else:
            issue_id = st.session_state.active_issue_id

        conn = get_connection()

        try:
            cursor = conn.cursor()

            # Check whether a ticket already exists for this issue
            cursor.execute(
                "SELECT ticket_id FROM support_tickets WHERE issue_id = ?",
                (issue_id,)
            )

            existing_ticket = cursor.fetchone()

            if existing_ticket:
                ticket_id = existing_ticket["ticket_id"]

            else:
                cursor.execute("""
                    INSERT INTO support_tickets (issue_id)
                    VALUES (?)
                """, (issue_id,))

                ticket_id = cursor.lastrowid
                conn.commit()

            st.session_state.escalation_confirmation = ticket_id

        except Exception as e:
            conn.rollback()
            st.error(f"Unable to create support ticket: {e}")

        finally:
            conn.close()

        st.rerun()


# --------------------------------------------------
# 4. SUPPORT DASHBOARD
# --------------------------------------------------

if page == "Support Dashboard":

    st.header("Support Operations Dashboard")
    st.write("Monitor and manage escalated student issues.")

    conn = get_connection()

    try:
        # Summary metrics
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                COUNT(*) AS total_tickets,
                SUM(CASE WHEN status = 'open' THEN 1 ELSE 0 END) AS open_tickets,
                SUM(CASE WHEN status = 'in_progress' THEN 1 ELSE 0 END) AS in_progress_tickets,
                SUM(CASE WHEN status = 'resolved' THEN 1 ELSE 0 END) AS resolved_tickets
            FROM support_tickets
        """)

        metrics = cursor.fetchone()

        # Total reported issues
        cursor.execute("SELECT COUNT(*) FROM issues")
        total_issues = cursor.fetchone()[0]

        st.subheader("Dashboard Overview")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Issues", total_issues)
        col2.metric("Open Tickets", metrics["open_tickets"] or 0)
        col3.metric("In Progress", metrics["in_progress_tickets"] or 0)
        col4.metric("Resolved", metrics["resolved_tickets"] or 0)

        st.divider()

        # Fetch support ticket details
        cursor.execute("""
            SELECT
                t.ticket_id,
                i.student_id,
                i.course_id,
                i.lecture_id,
                i.issue_type,
                i.description,
                d.failure_category,
                d.device,
                t.status,
                t.resolution_note,
                t.created_at
            FROM support_tickets t
            JOIN issues i ON t.issue_id = i.issue_id
            LEFT JOIN diagnostics d ON i.issue_id = d.issue_id
            ORDER BY t.created_at DESC
        """)

        tickets = cursor.fetchall()

        st.subheader("Escalated Support Tickets")

        if tickets:

            ticket_data = [
                {
                    "Ticket ID": f"#{row['ticket_id']}",
                    "Student ID": row["student_id"],
                    "Course": row["course_id"],
                    "Lecture": row["lecture_id"],
                    "Issue": row["issue_type"],
                    "Diagnostic Category": row["failure_category"],
                    "Device": row["device"],
                    "Status": row["status"],
                    "Created At": row["created_at"]
                }
                for row in tickets
            ]

            st.dataframe(
                pd.DataFrame(ticket_data),
                use_container_width=True,
                hide_index=True
            )

            st.divider()

            # Ticket management
            st.subheader("Manage Support Ticket")

            ticket_options = {
                f"#{row['ticket_id']} — {row['student_id']} — {row['status']}":
                row["ticket_id"]
                for row in tickets
            }

            with st.form("update_ticket_form"):

                selected_label = st.selectbox(
                    "Select a support ticket",
                    list(ticket_options.keys())
                )

                selected_id = ticket_options[selected_label]

                selected_ticket = next(
                    row for row in tickets
                    if row["ticket_id"] == selected_id
                )

                status_options = ["open", "in_progress", "resolved"]

                current_status = selected_ticket["status"]

                new_status = st.selectbox(
                    "Update ticket status",
                    status_options,
                    index=status_options.index(current_status)
                )

                resolution_note = st.text_area(
                    "Resolution note",
                    value=selected_ticket["resolution_note"] or "",
                    placeholder="Describe the action taken to resolve this issue..."
                )

                update_ticket = st.form_submit_button(
                    "Save Ticket Update",
                    type="primary",
                    use_container_width=True
                )

            if update_ticket:

                if new_status == "resolved" and not resolution_note.strip():
                    st.error(
                        "A resolution note is mandatory before resolving a ticket."
                    )

                else:
                    try:
                        cursor.execute("""
                            UPDATE support_tickets
                            SET
                                status = ?,
                                resolution_note = ?,
                                resolved_at = CASE
                                    WHEN ? = 'resolved' THEN CURRENT_TIMESTAMP
                                    ELSE NULL
                                END
                            WHERE ticket_id = ?
                        """, (
                            new_status,
                            resolution_note.strip(),
                            new_status,
                            selected_id
                        ))

                        cursor.execute("""
                            UPDATE issues
                            SET status = ?
                            WHERE issue_id = (
                                SELECT issue_id
                                FROM support_tickets
                                WHERE ticket_id = ?
                            )
                        """, (new_status, selected_id))

                        conn.commit()

                        st.success(
                            f"Ticket #{selected_id} updated successfully."
                        )

                        st.rerun()

                    except Exception as e:
                        conn.rollback()
                        st.error(f"Unable to update ticket: {e}")

        else:
            st.info(
                "No support tickets have been raised yet. "
                "Escalated student issues will appear here."
            )

    except Exception as e:
        st.error(f"Unable to load support dashboard: {e}")

    finally:
        conn.close()
