from datetime import date
from typing import Optional
from models import Task


def calculate_urgency(due_date: Optional[date]) -> int:
    if due_date == None:
        return 1

    days_left = (due_date - date.today()).days

    if days_left <= 0:
        return 5
    elif days_left == 1:
        return 4
    elif days_left <= 3:
        return 3
    elif days_left <= 7:
        return 2
    else:
        return 1


def calculate_priority(task: Task) -> float:
    urgency = calculate_urgency(task.due_date)
    importance = task.importance
    priority = (0.6 * urgency) + (0.4 * importance)
    return priority


def rank_tasks(tasks: list[Task]) -> list[Task]:
    incomplete_tasks = []

    for task in tasks:
        if not task.completed:
            incomplete_tasks.append(task)

    return sorted(incomplete_tasks, key=calculate_priority, reverse=True)

