# HiveBeast/core/conductor.py
from typing import Dict, List
from .synapse import Synapse, Signal, SignalType
from .blackboard import Blackboard
from rich.console import Console
from rich.panel import Panel

console = Console()

class Conductor:
    """
    Traffic Controller of the Hive.
    Intercepts TASK_CREATED and emits TASK_ASSIGNED.
    Prevents race conditions and manages priorities.
    """
    def __init__(self, synapse: Synapse, blackboard: Blackboard):
        self.synapse = synapse
        self.blackboard = blackboard
        self.synapse.subscribe(SignalType.TASK_CREATED, self.on_task_created)
        console.log("[bold yellow]🎼 Conductor is listening...[/bold yellow]")

    async def on_task_created(self, signal: Signal):
        task_ids = signal.data.get("task_ids", [])
        if not task_ids: return

        console.print(Panel(f"[yellow]🎼 Conductor: Intercepted {len(task_ids)} new tasks. Prioritizing...[/yellow]"))
        
        # Fetch tasks to check priority
        tasks = []
        for tid in task_ids:
            task = self.blackboard.get_task(tid)
            if task: tasks.append(task)
            
        # Sort by priority (Critical > High > Medium > Low)
        priority_map = {"critical": 0, "high": 1, "medium": 2, "low": 3}
        tasks.sort(key=lambda t: priority_map.get(t.priority, 99))
        
        assignments = []
        for task in tasks:
            # Logic: Coding tasks -> Coder, Planning -> Planner (if re-assigning)
            assigned_agent = "Coder" # Default for execution phase
            
            # Update Blackboard
            self.blackboard.update_task_agent(task.id, assigned_agent)
            
            assignments.append({"id": task.id, "agent": assigned_agent, "priority": task.priority})
            
            console.log(f"[yellow]  -> Task {task.id} ({task.priority}) assigned to {assigned_agent}[/yellow]")

        # Broadcast Assignments
        await self.synapse.broadcast(Signal(
            SignalType.TASK_ASSIGNED, 
            {"assignments": assignments}, 
            source="Conductor"
        ))
