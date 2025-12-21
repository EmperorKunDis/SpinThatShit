# HiveBeast/core/blackboard.py
from .models import ProjectState, Task
from rich.console import Console
import json

console = Console()

class Blackboard:
    """Sdílená paměť pro všechny agenty (Thread-safe logic would be here)"""
    def __init__(self, project_name: str):
        self.state = ProjectState(project_name=project_name)
        console.log(f"[green]🧠 Blackboard initialized for: {project_name}[/green]")

    def add_task(self, title: str) -> Task:
        new_task = Task(title=title)
        self.state.tasks.append(new_task)
        console.log(f"[yellow]📝 Blackboard updated: New Task '{title}' ({new_task.id})[/yellow]")
        return new_task

    def add_memory(self, content: str, type: str = "short_term", tags: list = None):
        """Add item to memory"""
        from .models import MemoryItem
        item = MemoryItem(content=content, type=type, tags=tags or [])
        if type == "short_term":
            self.state.memory.short_term.append(item)
            # Keep only last 20 items
            if len(self.state.memory.short_term) > 20:
                self.state.memory.short_term.pop(0)
        elif type == "long_term":
            # For long term, we assume content is Key:Value
            k, v = content.split(":", 1) if ":" in content else ("General", content)
            self.state.memory.long_term[k.strip()] = v.strip()
            
        console.log(f"[dim]🧠 Memory stored ({type}): {content[:40]}...[/dim]")

    def get_pending_tasks(self):
        return [t for t in self.state.tasks if t.status == 'pending']

    def get_task(self, task_id: str) -> Task:
        for t in self.state.tasks:
            if t.id == task_id: return t
        return None

    def update_task_agent(self, task_id: str, agent_name: str):
        task = self.get_task(task_id)
        if task:
            task.assigned_to = agent_name

    def update_task_status(self, task_id: str, status: str):
        from .validators import TaskValidator, QualityGateError
        
        task = self.get_task(task_id)
        if not task: return

        # Quality Gate Check
        try:
            TaskValidator.validate_transition(task, status)
        except QualityGateError as e:
            console.log(f"[bold red]🛡️ Quality Gate Error for Task {task_id}: {e}[/bold red]")
            # Revert to failed or keep current
            status = "failed"
            
        task.status = status
        console.log(f"[blue]🔄 Task {task_id} updated to {status}[/blue]")