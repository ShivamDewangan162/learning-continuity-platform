
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "data" / "learning_platform.db"


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")

    return conn


def initialize_database():
    conn = get_connection()

    conn.executescript("""
        CREATE TABLE IF NOT EXISTS issues (
            issue_id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            course_id TEXT NOT NULL,
            lecture_id TEXT NOT NULL,
            issue_type TEXT NOT NULL
                CHECK (issue_type IN ('playback', 'download')),
            description TEXT,
            status TEXT NOT NULL DEFAULT 'reported',
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS diagnostics (
            diagnostic_id INTEGER PRIMARY KEY AUTOINCREMENT,
            issue_id INTEGER NOT NULL UNIQUE,
            device TEXT,
            os_version TEXT,
            app_version TEXT,
            network_type TEXT,
            failure_category TEXT,
            FOREIGN KEY (issue_id)
                REFERENCES issues(issue_id)
                ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS recovery_attempts (
            attempt_id INTEGER PRIMARY KEY AUTOINCREMENT,
            issue_id INTEGER NOT NULL,
            recommended_action TEXT NOT NULL,
            outcome TEXT NOT NULL,
            attempted_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (issue_id)
                REFERENCES issues(issue_id)
                ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS support_tickets (
            ticket_id INTEGER PRIMARY KEY AUTOINCREMENT,
            issue_id INTEGER NOT NULL UNIQUE,
            status TEXT NOT NULL DEFAULT 'open'
                CHECK (status IN ('open', 'in_progress', 'resolved')),
            resolution_note TEXT,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            resolved_at TEXT,
            FOREIGN KEY (issue_id)
                REFERENCES issues(issue_id)
                ON DELETE CASCADE
        );

        CREATE INDEX IF NOT EXISTS idx_issues_status
            ON issues(status);

        CREATE INDEX IF NOT EXISTS idx_issues_created_at
            ON issues(created_at);

        CREATE INDEX IF NOT EXISTS idx_tickets_status
            ON support_tickets(status);
    """)

    conn.commit()
    conn.close()


if __name__ == "__main__":
    initialize_database()
    print("Database initialized successfully.")
    print(f"Database location: {DB_PATH}")
