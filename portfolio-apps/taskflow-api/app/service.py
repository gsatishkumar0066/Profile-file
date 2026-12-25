"""Core business logic and SQLite persistence for TaskFlow API."""

from __future__ import annotations

import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

VALID_STATUSES = {"todo", "in_progress", "done"}
VALID_PRIORITIES = {"low", "medium", "high"}


class ValidationError(ValueError):
    """Raised when incoming task data fails validation."""


class NotFoundError(LookupError):
    """Raised when a requested task does not exist."""


class TaskService:
    """Manages tasks stored in a SQLite database."""

    def __init__(self, db_path: str | Path = "taskflow.db") -> None:
        self.db_path = str(db_path)
        self._conn = sqlite3.connect(self.db_path, check_same_thread=False)
        self._conn.row_factory = sqlite3.Row
        self._init_schema()

    def _init_schema(self) -> None:
        self._conn.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL DEFAULT '',
                status TEXT NOT NULL DEFAULT 'todo',
                priority TEXT NOT NULL DEFAULT 'medium',
                due_date TEXT,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
            """
        )
        self._conn.commit()

    def close(self) -> None:
        self._conn.close()

    @staticmethod
    def _now_iso() -> str:
        return datetime.now(timezone.utc).isoformat()

    @staticmethod
    def _row_to_dict(row: sqlite3.Row) -> dict[str, Any]:
        return dict(row)

    def create_task(
        self,
        title: str,
        description: str = "",
        status: str = "todo",
        priority: str = "medium",
        due_date: str | None = None,
    ) -> dict[str, Any]:
        clean_title = (title or "").strip()
        if not clean_title:
            raise ValidationError("Task title is required.")
        if status not in VALID_STATUSES:
            raise ValidationError(f"Invalid status '{status}'. Expected one of {sorted(VALID_STATUSES)}.")
        if priority not in VALID_PRIORITIES:
            raise ValidationError(f"Invalid priority '{priority}'. Expected one of {sorted(VALID_PRIORITIES)}.")

        now = self._now_iso()
        cur = self._conn.execute(
            """
            INSERT INTO tasks (title, description, status, priority, due_date, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (clean_title, description.strip(), status, priority, due_date, now, now),
        )
        self._conn.commit()
        return self.get_task(int(cur.lastrowid))

    def get_task(self, task_id: int) -> dict[str, Any]:
        row = self._conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
        if row is None:
            raise NotFoundError(f"Task {task_id} not found.")
        return self._row_to_dict(row)

    def list_tasks(
        self,
        status: str | None = None,
        priority: str | None = None,
        search: str | None = None,
    ) -> list[dict[str, Any]]:
        clauses: list[str] = []
        params: list[Any] = []

        if status:
            if status not in VALID_STATUSES:
                raise ValidationError(f"Invalid status '{status}'.")
            clauses.append("status = ?")
            params.append(status)

        if priority:
            if priority not in VALID_PRIORITIES:
                raise ValidationError(f"Invalid priority '{priority}'.")
            clauses.append("priority = ?")
            params.append(priority)

        if search:
            clauses.append("(title LIKE ? OR description LIKE ?)")
            pattern = f"%{search.strip()}%"
            params.extend([pattern, pattern])

        sql = "SELECT * FROM tasks"
        if clauses:
            sql += " WHERE " + " AND ".join(clauses)
        sql += " ORDER BY id DESC"

        rows = self._conn.execute(sql, params).fetchall()
        return [self._row_to_dict(r) for r in rows]

    def update_task(self, task_id: int, **fields: Any) -> dict[str, Any]:
        existing = self.get_task(task_id)
        allowed = {"title", "description", "status", "priority", "due_date"}
        updates = {k: v for k, v in fields.items() if k in allowed}

        if "title" in updates:
            clean_title = (updates["title"] or "").strip()
            if not clean_title:
                raise ValidationError("Task title cannot be empty.")
            updates["title"] = clean_title
        if "description" in updates and updates["description"] is not None:
            updates["description"] = updates["description"].strip()
        if "status" in updates and updates["status"] not in VALID_STATUSES:
            raise ValidationError(f"Invalid status '{updates['status']}'.")
        if "priority" in updates and updates["priority"] not in VALID_PRIORITIES:
            raise ValidationError(f"Invalid priority '{updates['priority']}'.")

        if not updates:
            return existing

        updates["updated_at"] = self._now_iso()
        set_clause = ", ".join(f"{col} = ?" for col in updates)
        params = list(updates.values()) + [task_id]
        self._conn.execute(f"UPDATE tasks SET {set_clause} WHERE id = ?", params)
        self._conn.commit()
        return self.get_task(task_id)

    def delete_task(self, task_id: int) -> None:
        self.get_task(task_id)
        self._conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        self._conn.commit()

    def stats(self) -> dict[str, Any]:
        total = self._conn.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]
        by_status = {s: 0 for s in sorted(VALID_STATUSES)}
        for row in self._conn.execute("SELECT status, COUNT(*) AS cnt FROM tasks GROUP BY status"):
            by_status[row["status"]] = row["cnt"]
        by_priority = {p: 0 for p in sorted(VALID_PRIORITIES)}
        for row in self._conn.execute("SELECT priority, COUNT(*) AS cnt FROM tasks GROUP BY priority"):
            by_priority[row["priority"]] = row["cnt"]
        return {"total": total, "by_status": by_status, "by_priority": by_priority}
