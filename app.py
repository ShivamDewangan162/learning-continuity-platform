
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

st.title("Learning Continuity & Reliability Platform")
st.caption("Helping students recover access to learning content")


# --------------------------------------------------
# 2. SIDEBAR NAVIGATION
# --------------------------------------------------

st.sidebar.title("Learning Continuity")
st.sidebar.caption("Student Support System")

page = st.sidebar.radio(
    "Navigate",
    ["Student Portal", "Support Dashboard"]
)


# --------------------------------------------------
# 3. STUDENT PORTAL
# --------------------------------------------------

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

        issue_type = st.selectbox(
            "What went wrong?",
            ["playback", "download"],
            format_func=lambda x: (
                "Lecture is not playing"
                if x == "playback"
                else "Downloaded lecture is not working"
            )
        )

        description = st.text_area(
            "Describe the problem (optional)"
        )

        # ------------------------------------------
        # DEVICE INFORMATION
        # ------------------------------------------

        st.subheader("2. Device Information")

        device = st.selectbox(
            "Device",
            [
                "Android Phone",
                "iPhone",
                "Windows Laptop",
                "MacBook",
                "iPad",
                "Other"
            ]
        )

        os_version = st.text_input(
            "Operating System Version",
            value="Android 15"
        )

        app_version = st.text_input(
            "Application Version",
            value="1.0.0"
        )

        network_type = st.selectbox(
            "Network",
            ["Wi-Fi", "Mobile Data", "Offline"]
        )

        # ------------------------------------------
        # DIAGNOSTIC INFORMATION
        # ------------------------------------------

        st.subheader("3. Diagnostic Information")

        storage_low = st.checkbox(
            "Device storage is running low"
        )

        network_stable = st.checkbox(
            "Network connection is stable",
            value=True
        )

        download_complete = st.checkbox(
            "Download completed successfully"
        )

        submitted = st.form_submit_button(
            "Submit Issue & Run Diagnostics",
            type="primary"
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

        elif not os_version.strip() or not app_version.strip():

            st.error(
                "Operating System Version and Application Version are required."
            )

        else:

            diagnostic_input = {
                "storage_low": storage_low,
                "network_stable": network_stable,
                "app_version": app_version,
                "minimum_app_version": "1.0.0",
                "download_complete": download_complete
            }

            result = diagnose_issue(
                issue_type,
                diagnostic_input
            )

            conn = get_connection()

            try:

                cursor = conn.cursor()

                # Create issue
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
                    description.strip()
                ))

                issue_id = cursor.lastrowid

                # Save diagnostics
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
                    os_version.strip(),
                    app_version.strip(),
                    network_type,
                    result["failure_category"]
                ))

                # Save recovery recommendation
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

                # Clear previous confirmations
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

    if st.session_state.get("issue_reported", False):

        issue_id = st.session_state.active_issue_id

        result = st.session_state.diagnostic_result

        st.divider()

        st.success(
            f"Issue #{issue_id} recorded successfully."
        )

        st.subheader("Diagnostic Result")

        st.info(
            "Detected category: "
            + result["failure_category"].replace("_", " ").title()
        )

        st.subheader("Recommended Recovery Action")

        st.write(result["recommended_action"])

        st.write("**Did this resolve your problem?**")

        col1, col2 = st.columns(2)

        # ------------------------------------------
        # SUCCESSFUL RECOVERY
        # ------------------------------------------

        with col1:

            if st.button(
                "Yes, learning resumed",
                type="primary"
            ):

                conn = get_connection()

                try:

                    conn.execute("""
                        UPDATE issues
                        SET status = 'recovered'
                        WHERE issue_id = ?
                    """, (issue_id,))

                    conn.execute("""
                        UPDATE recovery_attempts
                        SET outcome = 'successful'
                        WHERE issue_id = ?
                        AND attempt_id = (
                            SELECT MAX(attempt_id)
                            FROM recovery_attempts
                            WHERE issue_id = ?
                        )
                    """, (issue_id, issue_id))

                    conn.commit()

                    st.session_state.recovery_confirmation = True
                    st.session_state.issue_reported = False

                finally:

                    conn.close()

                st.rerun()

        # ------------------------------------------
        # FAILED RECOVERY AND ESCALATION
        # ------------------------------------------

        with col2:

            if st.button("No, I still need help"):

                conn = get_connection()

                try:

                    # Record unsuccessful recovery
                    conn.execute("""
                        UPDATE recovery_attempts
                        SET outcome = 'failed'
                        WHERE issue_id = ?
                        AND attempt_id = (
                            SELECT MAX(attempt_id)
                            FROM recovery_attempts
                            WHERE issue_id = ?
                        )
                    """, (issue_id, issue_id))

                    # Update issue status
                    conn.execute("""
                        UPDATE issues
                        SET status = 'escalated'
                        WHERE issue_id = ?
                    """, (issue_id,))

                    # Create support ticket
                    conn.execute("""
                        INSERT OR IGNORE INTO support_tickets (
                            issue_id
                        )
                        VALUES (?)
                    """, (issue_id,))

                    # Retrieve ticket ID
                    ticket = conn.execute("""
                        SELECT ticket_id
                        FROM support_tickets
                        WHERE issue_id = ?
                    """, (issue_id,)).fetchone()

                    conn.commit()

                    st.session_state.escalation_confirmation = (
                        ticket["ticket_id"]
                    )

                    st.session_state.issue_reported = False

                except Exception:

                    conn.rollback()
                    st.error("Unable to escalate the issue.")

                finally:

                    conn.close()

                st.rerun()


# --------------------------------------------------
# 4. SUPPORT DASHBOARD
# --------------------------------------------------

elif page == "Support Dashboard":

    st.header("Support Operations")

    st.write(
        "Monitor student issues and inspect escalated support cases."
    )

    conn = get_connection()

    try:

        # Summary metrics
        total_issues = conn.execute("""
            SELECT COUNT(*) FROM issues
        """).fetchone()[0]

        escalated_issues = conn.execute("""
            SELECT COUNT(*)
            FROM issues
            WHERE status = 'escalated'
        """).fetchone()[0]

        recovered_issues = conn.execute("""
            SELECT COUNT(*)
            FROM issues
            WHERE status = 'recovered'
        """).fetchone()[0]

        open_tickets = conn.execute("""
            SELECT COUNT(*)
            FROM support_tickets
            WHERE status IN ('open', 'in_progress')
        """).fetchone()[0]

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Issues", total_issues)
        col2.metric("Escalated Issues", escalated_issues)
        col3.metric("Recovered Issues", recovered_issues)
        col4.metric("Open Tickets", open_tickets)

        st.divider()

        # Issue and ticket details
        st.subheader("Support Case Management")

        records = conn.execute("""
            SELECT
                i.issue_id,
                t.ticket_id,
                i.student_id,
                i.course_id,
                i.lecture_id,
                i.issue_type,
                d.failure_category,
                d.device,
                d.os_version,
                d.app_version,
                d.network_type,
                i.status AS issue_status,
                t.status AS ticket_status,
                t.resolution_note,
                t.resolved_at,
                i.created_at
            FROM issues i
            JOIN diagnostics d
                ON i.issue_id = d.issue_id
            LEFT JOIN support_tickets t
                ON i.issue_id = t.issue_id
            ORDER BY i.created_at DESC
        """).fetchall()

        if records:

            df = pd.DataFrame(
                [dict(row) for row in records]
            )

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

            st.subheader("Inspect a Support Case")
        
            ticket_records = [
                    dict(row) for row in records
                    if row["ticket_id"] is not None
                ]

            if ticket_records:
                selected_ticket = st.selectbox(
                    "Select Ticket",
                    [row["ticket_id"] for row in ticket_records]
                        )

                selected = next(
                        row for row in ticket_records
                        if row["ticket_id"] == selected_ticket
                    )

                st.write(f"**Student:** {selected['student_id']}")
                st.write(f"**Failure:** {selected['failure_category']}")
                st.write(f"**Device:** {selected['device']}")
                st.write(f"**Operating System:** {selected['os_version']}")
                st.write(f"**Application Version:** {selected['app_version']}")
                st.write(f"**Network:** {selected['network_type']}")
                st.write(f"**Issue Type:** {selected['issue_type']}")

                st.write(f"**Current Ticket Status:** {selected['ticket_status']}")

                st.divider()

                st.subheader("Update Support Ticket")

                status_options = [
                        "open",
                        "in_progress",
                        "resolved"
                    ]

                current_status = selected["ticket_status"]

                with st.form("update_ticket_form"):

                        new_status = st.selectbox(
                            "Ticket Status",
                            status_options,
                            index=status_options.index(current_status)
                        )

                        resolution_note = st.text_area(
                            "Resolution Note",
                            value=selected["resolution_note"] or "",
                            placeholder="Describe the action taken to resolve the issue."
                        )

                        save_ticket = st.form_submit_button(
                            "Save Ticket Update",
                            type="primary"
                        )

                        if save_ticket:

                            if new_status == "resolved" and not resolution_note.strip():

                                st.error(
                                    "A resolution note is mandatory before resolving a ticket."
                                )

                            else:

                                update_conn = get_connection()

                                try:

                                    update_conn.execute("""
                                        UPDATE support_tickets
                                        SET
                                            status = ?,
                                            resolution_note = ?,
                                            resolved_at = CASE
                                                WHEN ? = 'resolved'
                                                THEN CURRENT_TIMESTAMP
                                                ELSE NULL
                                            END
                                        WHERE ticket_id = ?
                                    """, (
                                        new_status,
                                        resolution_note.strip(),
                                        new_status,
                                        selected_ticket
                                    ))

                                    issue_status = (
                                        "resolved"
                                        if new_status == "resolved"
                                        else "escalated"
                                    )

                                    update_conn.execute("""
                                        UPDATE issues
                                        SET status = ?
                                        WHERE issue_id = ?
                                    """, (
                                        issue_status,
                                        selected["issue_id"]
                                    ))

                                    update_conn.commit()

                                    st.success("Support ticket updated successfully.")
                                    st.rerun()

                                except Exception as e:

                                    update_conn.rollback()
                                    st.error(f"Unable to update ticket: {e}")

                                finally:

                                    update_conn.close()

                if selected["resolution_note"]:
                    st.write("**Previous Resolution Note:**")
                    st.info(selected["resolution_note"])

                if selected["resolved_at"]:
                    st.write(
                        f"**Resolved At:** {selected['resolved_at']}"
                    )

            else:

                st.info("No escalated support tickets yet.")

        else:

            st.info("No student issues have been reported yet.")

    finally:

        conn.close()
