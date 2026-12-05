from dataclasses import dataclass
from datetime import date
from typing import Optional

@dataclass
class Task:
    task_id: int
    title: str
    category_id: int
    importance: int
    due_date: Optional[date] = None
    description: str = ""
    est_min: Optional[int] = None
    completed: bool = False

@dataclass
class Category:
    category_id: int
    name: str
    color: str

@dataclass
class Subtask:
    subtask_id: int
    task_id: int
    title: str
    order: int
    est_min: Optional[int] = None
    completed: bool = False

