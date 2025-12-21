# HiveBeast/agents/planner.py
from .base import BaseAgent
from ..core.synapse import Signal, SignalType
from ..core.blackboard import Blackboard
from rich.panel import Panel
from rich.console import Console

console = Console()

class PlannerAgent(BaseAgent):
    def __init__(self, synapse, blackboard, llm_provider="mock"):
        super().__init__("Planner", synapse, blackboard, llm_provider)

    def setup_specific_listeners(self):
        self.synapse.subscribe(SignalType.SYSTEM_BOOT, self.act)
        # Could also listen for "REPLAN_REQUESTED"

    async def act(self, signal: Signal):
        if signal.type == SignalType.SYSTEM_BOOT:
            console.print(Panel(f"[magenta]{self.role}: Awakening... Analyzing project state.[/magenta]"))
            
            # 1. Read Blackboard
            pending = self.blackboard.get_pending_tasks()
            
            if not pending:
                # 2. Think (LLM) - Analysis of project
                console.log(f"[magenta]{self.role}: Reading 'project_brief.md'...[/magenta]")
                
                # Read the user's brief
                try:
                    with open("project_brief.md", "r") as f:
                        user_brief = f.read()
                except FileNotFoundError:
                    user_brief = "No brief found. Please create 'project_brief.md' with your requirements."
                    console.log("[yellow]Warning: project_brief.md not found. Using default.[/yellow]")

                prompt = f"""
                Analyze the USER BRIEF provided below and generate a list of initial tasks to start the project.
                
                USER BRIEF:
                {user_brief}
                
                OUTPUT FORMAT:
                Return a list of tasks, one per line.
                Example:
                Create file: package.json
                Create file: main.js
                """
                
                plan_text = await self.think(prompt)
                
                # 3. Act (Update Blackboard)
                console.print(f"[magenta]{self.role} Decided:[/magenta] Generated plan from Claude.")
                
                new_task_ids = []
                for line in plan_text.split('\n'):
                    line = line.strip()
                    if line and not line.startswith('#'):
                        # heuristic to extract task title
                        title = line.strip("-* ")
                        task = self.blackboard.add_task(title)
                        new_task_ids.append(task.id)
                
                # 4. Signal
                if new_task_ids:
                    await self.synapse.broadcast(Signal(
                        SignalType.TASK_CREATED, 
                        {"task_ids": new_task_ids}, 
                        source=self.role
                    ))
            else:
                console.print(Panel(f"[magenta]{self.role}: Tasks already exist. Sleeping.[/magenta]"))
