from models import Task, Category, Subtask
from datetime import date
from prioritization import calculate_urgency, calculate_priority, rank_tasks

# mock category data
school = Category(1, "School", "#F5D5E4")
home = Category(2, "Home", "#E4D5F5")
other = Category(3, "Other", "#DCEBD6")

# mock task data
task1 = Task(
    task_id = 1,
    title = "Study for final exam",
    category_id = school.category_id,
    importance = 5,
    due_date = date(2026, 12, 8),
    description = "Review chapters 1-5",
    est_min = 120
)

task2 = Task(
    task_id = 2,
    title = "Finish homework",
    category_id = school.category_id,
    importance = 4,
    due_date = date(2026, 12, 5),
    description = "Finish lecture notes",
    est_min = 30
)

task3 = Task(
    task_id = 3,
    title = "Do laundry",
    category_id = home.category_id,
    importance = 3,
    due_date = date(2026, 12, 6),
    description = "Put clothes in washer, dryer, fold, and put away",
    est_min = 15
)

task4 = Task(
    task_id = 4,
    title = "Clean bedroom",
    category_id = home.category_id,
    importance = 2,
    due_date = None,
    description = "Pick up trash, wipe surfaces, vacuum",
    est_min = 45
)

task5 = Task(
    task_id = 5,
    title = "Buy groceries",
    category_id = other.category_id,
    importance = 4,
    due_date = date(2026, 12, 7),
    description = "Aldi and walmart, pasta ingredients",
    est_min = 30
)

task6 = Task(
    task_id = 6,
    title = "Submit essay",
    category_id = school.category_id,
    importance = 5,
    due_date = date(2026, 12, 4),
    description = "Essay for English101",
    est_min = 60
)

task7 = Task(
    task_id = 7,
    title = "Organize desk",
    category_id = home.category_id,
    importance = 1,
    due_date = None,
    description = "Clear papers and get rid of dust",
    est_min = 10
)

task8 = Task(
    task_id = 8,
    title = "Complete quiz",
    category_id = school.category_id,
    importance = 5,
    due_date = date(2026, 12, 5),
    description = "Complete AI quiz over Turing Machines",
    est_min = 20,
    completed = True
)

categories = [school, home, other]
tasks = [task1, task2, task3, task4,
         task5, task6, task7, task8]

# Test categories
"""
for category in categories:
    print(category)

# Test tasks
for task in tasks:
    print(task)

for task in tasks:
    print(task.title, calculate_urgency(task.due_date))

for task in tasks:
    print(task.title, round(calculate_priority(task), 2))
"""

ranked_tasks = rank_tasks(tasks)

for task in ranked_tasks:
    print(task.title, round(calculate_priority(task), 2))