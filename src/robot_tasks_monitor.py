from __future__ import annotations

import logging
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from typing import Iterable, List, Protocol


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
)
logger = logging.getLogger("robot_tasks_monitor")


class ApiError(Exception):
    """Raised when the task API cannot be reached or returns invalid data."""


@dataclass
class Task:
    id: int
    status: str
    updated_at: datetime


class TaskApiClient(Protocol):
    def get_tasks(self) -> List[Task]:
        """Return a list of tasks from the robot API."""


class MockTaskApiClient:
    """Demo client that mimics a robot API without network access."""

    def get_tasks(self) -> List[Task]:
        now = datetime.now(timezone.utc)
        raw_tasks = [
            {"id": 101, "status": "IN_PROGRESS", "updated_at": now - timedelta(minutes=4)},
            {"id": 102, "status": "IN_PROGRESS", "updated_at": now - timedelta(minutes=16)},
            {"id": 103, "status": "COMPLETED", "updated_at": now - timedelta(minutes=1)},
            {"id": 104, "status": "FAILED", "updated_at": now - timedelta(minutes=30)},
            {"id": 105, "status": "IN_PROGRESS", "updated_at": now - timedelta(minutes=25)},
        ]
        return [Task(**item) for item in raw_tasks]


def fetch_tasks(client: TaskApiClient) -> List[Task]:
    try:
        tasks = client.get_tasks()
        logger.info("Received %s tasks from API", len(tasks))
        return tasks
    except Exception as exc:
        logger.exception("Failed to fetch tasks from API")
        raise ApiError("Could not fetch tasks from API") from exc


def find_stale_tasks(
    tasks: Iterable[Task],
    stale_after_minutes: int = 10,
    now: datetime | None = None,
) -> List[Task]:
    reference_time = now or datetime.now(timezone.utc)
    threshold = reference_time - timedelta(minutes=stale_after_minutes)

    stale_tasks = [
        task
        for task in tasks
        if task.status == "IN_PROGRESS" and task.updated_at < threshold
    ]
    logger.info(
        "Found %s stale tasks older than %s minutes",
        len(stale_tasks),
        stale_after_minutes,
    )
    return stale_tasks


def print_stale_tasks(tasks: Iterable[Task]) -> None:
    task_list = list(tasks)
    if not task_list:
        print("Stale tasks were not found.")
        return

    print("Stale tasks:")
    for task in task_list:
        print(
            f"- id={task.id}, status={task.status}, "
            f"updated_at={task.updated_at.isoformat()}"
        )


def main() -> int:
    client = MockTaskApiClient()

    try:
        tasks = fetch_tasks(client)
        stale_tasks = find_stale_tasks(tasks, stale_after_minutes=10)
        print_stale_tasks(stale_tasks)
        return 0
    except ApiError as exc:
        logger.error("Monitoring failed: %s", exc)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
