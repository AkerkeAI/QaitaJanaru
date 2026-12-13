"""Ensure the users table has every column required by the current ORM model.

Safe to run repeatedly: existing columns and user data are preserved.
"""
from sqlalchemy import text

from app.db.session import engine


USER_COLUMNS = {
    "phone": "VARCHAR",
    "phone_verified": "BOOLEAN DEFAULT FALSE",
    "age": "INTEGER",
    "city": "VARCHAR",
    "eco_points": "INTEGER DEFAULT 50",
    "level": "INTEGER DEFAULT 1",
    "level_progress_percent": "INTEGER DEFAULT 0",
    "total_experience": "INTEGER DEFAULT 0",
    "streak": "INTEGER DEFAULT 0",
    "total_scans": "INTEGER DEFAULT 0",
    "last_login_date": "DATE",
    "last_seen_at": "DATE",
    "last_penalty_applied_date": "DATE",
    "task_progress": "JSON",
    "claimed_rewards": "JSON DEFAULT '[]'::json",
    "completed_daily_tasks": "JSON DEFAULT '[]'::json",
    "completed_weekly_tasks": "JSON DEFAULT '[]'::json",
    "completed_achievement_chapters": "JSON DEFAULT '[]'::json",
    "last_daily_reset": "TIMESTAMP",
    "last_weekly_reset": "TIMESTAMP",
    "current_week_set": "VARCHAR(50) DEFAULT 'week-set-a'",
    "scans_used_today": "INTEGER DEFAULT 0",
    "assistant_messages_today": "INTEGER DEFAULT 0",
    "last_limit_reset_date": "DATE",
}


def upgrade():
    with engine.begin() as connection:
        for column, definition in USER_COLUMNS.items():
            connection.execute(
                text(
                    f'ALTER TABLE users ADD COLUMN IF NOT EXISTS "{column}" {definition}'
                )
            )


if __name__ == "__main__":
    upgrade()
    print("users schema is up to date")
