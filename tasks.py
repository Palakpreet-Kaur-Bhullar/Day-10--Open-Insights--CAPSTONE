"""Core task-management logic for the TaskFlow service."""

# In-memory task store. Each task: {"id", "title", "priority", "done"}
_tasks = []
_next_id = 1


def add_task(title, priority="medium"):
    """Create a new task and return it."""
    global _next_id
    task = {"id": _next_id, "title": title, "priority": priority, "done": False}
    _tasks.append(task)
    _next_id += 1
    return task


def complete_task(task_id):
    """Mark the task with the given id as done. Returns the task, or None if not found."""
    for task in _tasks:
        if task["id"] == task_id:
            task["done"] = True
            return task
    return None


def get_active_tasks():
    """Return the list of tasks that are not yet done."""
    # BUG: returns every task instead of filtering out completed ones
    return _tasks


def get_tasks_by_priority(priority):
    """Return all tasks matching the given priority."""
    return [t for t in _tasks if t["priority"] == priority]


def reset():
    """Clear all tasks (used by tests)."""
    global _tasks, _next_id
    _tasks = []
    _next_id = 1
