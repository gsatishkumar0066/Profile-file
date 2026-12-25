"""Lightweight HTTP JSON server exposing TaskService endpoints."""

from __future__ import annotations

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from app.service import NotFoundError, TaskService, ValidationError

SERVICE = TaskService(os.environ.get("TASKFLOW_DB", "taskflow.db"))


class TaskHandler(BaseHTTPRequestHandler):
    def _send_json(self, status_code: int, payload: dict | list) -> None:
        body = json.dumps(payload, indent=2).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _read_json(self) -> dict:
        length = int(self.headers.get("Content-Length", "0"))
        if length == 0:
            return {}
        raw = self.rfile.read(length).decode("utf-8")
        return json.loads(raw)

    def _parse_task_id(self, path: str) -> int | None:
        parts = path.strip("/").split("/")
        if len(parts) == 2 and parts[0] == "tasks" and parts[1].isdigit():
            return int(parts[1])
        return None

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path.rstrip("/") or "/"
        qs = parse_qs(parsed.query)

        try:
            if path == "/health":
                return self._send_json(200, {"status": "ok"})
            if path == "/stats":
                return self._send_json(200, SERVICE.stats())
            if path == "/tasks":
                tasks = SERVICE.list_tasks(
                    status=qs.get("status", [None])[0],
                    priority=qs.get("priority", [None])[0],
                    search=qs.get("q", [None])[0],
                )
                return self._send_json(200, {"tasks": tasks})
            task_id = self._parse_task_id(path)
            if task_id is not None:
                return self._send_json(200, SERVICE.get_task(task_id))
            return self._send_json(404, {"error": "Endpoint not found."})
        except ValidationError as exc:
            return self._send_json(400, {"error": str(exc)})
        except NotFoundError as exc:
            return self._send_json(404, {"error": str(exc)})

    def do_POST(self) -> None:
        if self.path.rstrip("/") != "/tasks":
            return self._send_json(404, {"error": "Endpoint not found."})
        try:
            data = self._read_json()
            task = SERVICE.create_task(
                title=data.get("title", ""),
                description=data.get("description", ""),
                status=data.get("status", "todo"),
                priority=data.get("priority", "medium"),
                due_date=data.get("due_date"),
            )
            return self._send_json(201, task)
        except (json.JSONDecodeError, ValidationError) as exc:
            return self._send_json(400, {"error": str(exc)})

    def do_PATCH(self) -> None:
        task_id = self._parse_task_id(self.path.rstrip("/"))
        if task_id is None:
            return self._send_json(404, {"error": "Endpoint not found."})
        try:
            data = self._read_json()
            task = SERVICE.update_task(task_id, **data)
            return self._send_json(200, task)
        except (json.JSONDecodeError, ValidationError) as exc:
            return self._send_json(400, {"error": str(exc)})
        except NotFoundError as exc:
            return self._send_json(404, {"error": str(exc)})

    def do_DELETE(self) -> None:
        task_id = self._parse_task_id(self.path.rstrip("/"))
        if task_id is None:
            return self._send_json(404, {"error": "Endpoint not found."})
        try:
            SERVICE.delete_task(task_id)
            return self._send_json(200, {"deleted": task_id})
        except NotFoundError as exc:
            return self._send_json(404, {"error": str(exc)})


def run() -> None:
    host = os.environ.get("TASKFLOW_HOST", "127.0.0.1")
    port = int(os.environ.get("TASKFLOW_PORT", "8000"))
    server = ThreadingHTTPServer((host, port), TaskHandler)
    print(f"TaskFlow API listening on http://{host}:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down...")
    finally:
        server.server_close()


if __name__ == "__main__":
    run()
