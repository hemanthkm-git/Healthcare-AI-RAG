
import sqlite3
import json
import uuid

from pathlib import Path
from datetime import datetime, timezone

DB_PATH = Path("data/reviews/reviews.db")

def utc_now():

    return datetime.now(
        timezone.utc
    ).isoformat()

def connect():

    DB_PATH.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    connection = sqlite3.connect(DB_PATH)

    connection.row_factory = sqlite3.Row

    return connection

def initialize_database():

    with connect() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS reviews (
                review_id TEXT PRIMARY KEY,
                question TEXT NOT NULL,
                proposed_answer TEXT,
                evidence_json TEXT,
                review_reason TEXT,
                status TEXT NOT NULL,
                reviewer TEXT,
                corrected_answer TEXT,
                feedback TEXT,
                created_at TEXT,
                reviewed_at TEXT
            )
        """)

def create_review(state):

    initialize_database()

    review_id = str(uuid.uuid4())

    with connect() as connection:

        connection.execute("""
            INSERT INTO reviews (
                review_id,
                question,
                proposed_answer,
                evidence_json,
                review_reason,
                status,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            review_id,
            state.get("question", ""),
            state.get("provisional_answer", ""),
            json.dumps(
                state.get("evidence_sources")
                or state.get("retrieved_chunks", []),
                default=str,
            ),
            state.get("review_reason")
            or state.get("routing_reason")
            or "Clinical verification required.",
            "pending",
            utc_now(),
        ))

    return review_id

def list_reviews(status="pending"):

    initialize_database()

    with connect() as connection:

        rows = connection.execute("""
            SELECT *
            FROM reviews
            WHERE status = ?
            ORDER BY created_at DESC
        """, (status,)).fetchall()

    return [dict(row) for row in rows]

def submit_review(
    review_id,
    reviewer,
    decision,
    feedback,
    corrected_answer="",
):

    if decision not in (
        "approved",
        "corrected",
        "rejected",
    ):
        raise ValueError("Invalid review decision.")

    if not reviewer.strip() or not feedback.strip():
        raise ValueError(
            "Reviewer and feedback are required."
        )

    if (
        decision == "corrected"
        and not corrected_answer.strip()
    ):
        raise ValueError(
            "Corrected answer is required."
        )

    with connect() as connection:

        cursor = connection.execute("""
            UPDATE reviews
            SET status = ?,
                reviewer = ?,
                feedback = ?,
                corrected_answer = ?,
                reviewed_at = ?
            WHERE review_id = ?
              AND status = 'pending'
        """, (
            decision,
            reviewer,
            feedback,
            corrected_answer,
            utc_now(),
            review_id,
        ))

        if cursor.rowcount != 1:

            raise ValueError(
                "Review does not exist or is already completed."
            )

def human_review_node(state):

    review_id = create_review(state)

    return {
        "review_id": review_id,
        "answer": "",
        "requires_human_review": True,
        "review_status": "pending",
        "workflow_status": "human_review_required",
    }