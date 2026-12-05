from datetime import date, timedelta
from models import Task
from prioritization import (
    calculate_urgency,
    calculate_priority,
    rank_tasks
)

def test_urgency_overdue():
    due_date = date.today() - timedelta(days=1)

    assert calculate_urgency(due_date) == 5

def test_urgency_today():
    due_date = date.today()
    
    assert calculate_urgency(due_date) == 5

def test_urgency_tomorrow():
    due_date = date.today() + timedelta(days=1)
        
    assert calculate_urgency(due_date) == 4

def test_urgency_three_days():
    due_date = date.today() + timedelta(days=3)
    
    assert calculate_urgency(due_date) == 3

def test_urgency_seven_days():
    due_date = date.today() + timedelta(days=7)
    
    assert calculate_urgency(due_date) == 2

def test_urgency_future():
    due_date = date.today() + timedelta(days=10)
    
    assert calculate_urgency(due_date) == 1

def test_urgency_no_deadline():
    due_date = None

    assert calculate_urgency(due_date) == 1

def test_priority_weighted_score():
    task = Task(
        task_id = 1,
        title = "Test task",
        category_id = 1,
        importance = 5,
        due_date = date.today() + timedelta(days=3)
    )

    assert round(calculate_priority(task), 2) == 3.8

def test_priority_minimum():
    task = Task(
            task_id = 1,
            title = "Test task",
            category_id = 1,
            importance = 1,
            due_date = None
        )

    assert round(calculate_priority(task), 2) == 1.0


def test_priority_maximum():
    task = Task(
        task_id = 1,
        title = "Test task",
        category_id = 1,
        importance = 5,
        due_date = date.today()
    )

    assert round(calculate_priority(task), 2) == 5.0


def test_rank_tasks_order():
    task1 = Task(
        task_id=1,
        title="Low priority task",
        category_id=1,
        importance=1,
        due_date=None
    )

    task2 = Task(
        task_id=2,
        title="High priority task",
        category_id=1,
        importance=5,
        due_date=date.today()
    )

    tasks = [task1, task2]

    ranked_tasks = rank_tasks(tasks)

    assert ranked_tasks == [task2, task1]

def test_rank_tasks_exclude_completed():
    task1 = Task(
        task_id=1,
        title="Incomplete task",
        category_id=1,
        importance=1,
        due_date=None
    )

    task2 = Task(
        task_id=2,
        title="Complete task",
        category_id=1,
        importance=5,
        due_date=date.today(),
        completed = True
    )

    tasks = [task1, task2]

    ranked_tasks = rank_tasks(tasks)

    assert ranked_tasks == [task1]

def test_rank_tasks_empty():
    tasks = []

    ranked_tasks = rank_tasks(tasks)

    assert ranked_tasks == []

def test_rank_tasks_all_completed():
    task1 = Task(
        task_id=1,
        title="Complete task",
        category_id=1,
        importance=1,
        due_date=None,
        completed = True
    )

    task2 = Task(
        task_id=2,
        title="Complete task",
        category_id=1,
        importance=5,
        due_date=date.today(),
        completed = True
    )

    tasks = [task1, task2]

    ranked_tasks = rank_tasks(tasks)

    assert ranked_tasks == []