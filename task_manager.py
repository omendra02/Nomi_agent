"""Task and reminder management for Nomi."""

import json
from datetime import datetime, timedelta
from typing import List, Dict, Optional
from dataclasses import dataclass, asdict
from enum import Enum
import config

class TaskPriority(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"

class TaskStatus(Enum):
    TODO = "todo"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"

@dataclass
class Task:
    id: str
    title: str
    description: str = ""
    priority: str = TaskPriority.MEDIUM.value
    status: str = TaskStatus.TODO.value
    created_at: str = ""
    due_date: Optional[str] = None
    completed_at: Optional[str] = None
    tags: List[str] = None
    
    def __post_init__(self):
        if not self.created_at:
            self.created_at = datetime.now().isoformat()
        if self.tags is None:
            self.tags = []
    
    def to_dict(self) -> Dict:
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict):
        return cls(**data)

class TaskManager:
    """Manage tasks, reminders, and to-do lists."""
    
    def __init__(self):
        self.tasks: List[Task] = []
        self.load_tasks()
    
    def add_task(self, title: str, description: str = "", priority: str = "medium", 
                 due_date: Optional[str] = None, tags: List[str] = None) -> Task:
        """Add a new task."""
        task_id = f"task_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        task = Task(
            id=task_id,
            title=title,
            description=description,
            priority=priority,
            due_date=due_date,
            tags=tags or []
        )
        self.tasks.append(task)
        self.save_tasks()
        return task
    
    def get_task(self, task_id: str) -> Optional[Task]:
        """Get a task by ID."""
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def update_task(self, task_id: str, **kwargs) -> Optional[Task]:
        """Update a task's properties."""
        task = self.get_task(task_id)
        if task:
            for key, value in kwargs.items():
                if hasattr(task, key):
                    setattr(task, key, value)
            
            if kwargs.get("status") == TaskStatus.COMPLETED.value and not task.completed_at:
                task.completed_at = datetime.now().isoformat()
            
            self.save_tasks()
            return task
        return None
    
    def delete_task(self, task_id: str) -> bool:
        """Delete a task."""
        task = self.get_task(task_id)
        if task:
            self.tasks.remove(task)
            self.save_tasks()
            return True
        return False
    
    def get_tasks(self, status: Optional[str] = None, priority: Optional[str] = None,
                  tag: Optional[str] = None) -> List[Task]:
        """Get tasks filtered by status, priority, or tag."""
        filtered = self.tasks
        
        if status:
            filtered = [t for t in filtered if t.status == status]
        if priority:
            filtered = [t for t in filtered if t.priority == priority]
        if tag:
            filtered = [t for t in filtered if tag in t.tags]
        
        return filtered
    
    def get_overdue_tasks(self) -> List[Task]:
        """Get tasks that are overdue."""
        now = datetime.now()
        overdue = []
        
        for task in self.tasks:
            if task.status not in [TaskStatus.COMPLETED.value, TaskStatus.CANCELLED.value]:
                if task.due_date:
                    try:
                        due = datetime.fromisoformat(task.due_date)
                        if due < now:
                            overdue.append(task)
                    except:
                        pass
        
        return overdue
    
    def get_today_tasks(self) -> List[Task]:
        """Get tasks due today."""
        today = datetime.now().date()
        today_tasks = []
        
        for task in self.tasks:
            if task.status not in [TaskStatus.COMPLETED.value, TaskStatus.CANCELLED.value]:
                if task.due_date:
                    try:
                        due = datetime.fromisoformat(task.due_date).date()
                        if due == today:
                            today_tasks.append(task)
                    except:
                        pass
        
        return today_tasks
    
    def get_upcoming_tasks(self, days: int = 7) -> List[Task]:
        """Get tasks due in the next N days."""
        now = datetime.now()
        future = now + timedelta(days=days)
        upcoming = []
        
        for task in self.tasks:
            if task.status not in [TaskStatus.COMPLETED.value, TaskStatus.CANCELLED.value]:
                if task.due_date:
                    try:
                        due = datetime.fromisoformat(task.due_date)
                        if now <= due <= future:
                            upcoming.append(task)
                    except:
                        pass
        
        return sorted(upcoming, key=lambda t: t.due_date or "")
    
    def get_stats(self) -> Dict:
        """Get task statistics."""
        total = len(self.tasks)
        completed = len([t for t in self.tasks if t.status == TaskStatus.COMPLETED.value])
        in_progress = len([t for t in self.tasks if t.status == TaskStatus.IN_PROGRESS.value])
        todo = len([t for t in self.tasks if t.status == TaskStatus.TODO.value])
        overdue = len(self.get_overdue_tasks())
        
        return {
            "total": total,
            "completed": completed,
            "in_progress": in_progress,
            "todo": todo,
            "overdue": overdue,
            "completion_rate": (completed / total * 100) if total > 0 else 0
        }
    
    def load_tasks(self):
        """Load tasks from file."""
        if config.TASKS_FILE.exists():
            try:
                with open(config.TASKS_FILE, 'r') as f:
                    data = json.load(f)
                    self.tasks = [Task.from_dict(t) for t in data]
            except Exception:
                self.tasks = []
    
    def save_tasks(self):
        """Save tasks to file."""
        try:
            with open(config.TASKS_FILE, 'w') as f:
                json.dump([t.to_dict() for t in self.tasks], f, indent=2)
        except Exception as e:
            print(f"Warning: Could not save tasks: {e}")
    
    def clear_completed(self):
        """Remove all completed tasks."""
        self.tasks = [t for t in self.tasks if t.status != TaskStatus.COMPLETED.value]
        self.save_tasks()

