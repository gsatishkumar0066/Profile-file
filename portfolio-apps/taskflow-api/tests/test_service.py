import unittest

from app.service import NotFoundError, TaskService, ValidationError


class TestTaskService(unittest.TestCase):
    def setUp(self) -> None:
        self.svc = TaskService(":memory:")

    def tearDown(self) -> None:
        self.svc.close()

    def test_create_and_fetch_task(self) -> None:
        created = self.svc.create_task("Write API docs", priority="high")
        fetched = self.svc.get_task(created["id"])
        self.assertEqual(fetched["title"], "Write API docs")
        self.assertEqual(fetched["priority"], "high")
        self.assertEqual(fetched["status"], "todo")

    def test_validation_rejects_empty_title(self) -> None:
        with self.assertRaises(ValidationError):
            self.svc.create_task("   ")

    def test_validation_rejects_invalid_status(self) -> None:
        with self.assertRaises(ValidationError):
            self.svc.create_task("Ship feature", status="blocked")

    def test_list_filters_and_search(self) -> None:
        self.svc.create_task("Build login page", status="in_progress", priority="high")
        self.svc.create_task("Refactor SQL queries", status="todo", priority="low")
        self.svc.create_task("Fix login bug", status="done", priority="high")

        self.assertEqual(len(self.svc.list_tasks(status="in_progress")), 1)
        self.assertEqual(len(self.svc.list_tasks(priority="high")), 2)
        self.assertEqual(len(self.svc.list_tasks(search="login")), 2)

    def test_update_and_delete(self) -> None:
        task = self.svc.create_task("Initial task")
        updated = self.svc.update_task(task["id"], title="Updated task", status="done")
        self.assertEqual(updated["title"], "Updated task")
        self.assertEqual(updated["status"], "done")

        self.svc.delete_task(task["id"])
        with self.assertRaises(NotFoundError):
            self.svc.get_task(task["id"])

    def test_stats_aggregation(self) -> None:
        self.svc.create_task("Task A", status="todo", priority="high")
        self.svc.create_task("Task B", status="done", priority="low")
        stats = self.svc.stats()
        self.assertEqual(stats["total"], 2)
        self.assertEqual(stats["by_status"]["todo"], 1)
        self.assertEqual(stats["by_status"]["done"], 1)


if __name__ == "__main__":
    unittest.main()
