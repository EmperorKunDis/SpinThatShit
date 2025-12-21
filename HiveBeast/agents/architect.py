# HiveBeast/agents/architect.py
from .base import BaseAgent
from ..core.synapse import Signal, SignalType
from ..core.blackboard import Blackboard
from ..core.memory import ContextComposer
from ..evolution.introspector import Introspector
from rich.panel import Panel
from rich.console import Console

console = Console()

class ArchitectAgent(BaseAgent):
    """
    The Mastermind. 
    Maintains the structural integrity and long-term vision.
    Decides IF code needs to be written or IF the system needs evolution.
    """
    def __init__(self, synapse, blackboard, llm_provider="mock"):
        super().__init__("Architect", synapse, blackboard, llm_provider)
        self.context_composer = ContextComposer(blackboard)

    def setup_specific_listeners(self):
        # Listens to high-level signals
        self.synapse.subscribe(SignalType.ERROR_DETECTED, self.analyze_failure)
        self.synapse.subscribe(SignalType.SYSTEM_BOOT, self.review_structure)

    async def act(self, signal: Signal):
        pass # Not used directly, specific handlers used

    async def review_structure(self, signal: Signal):
        console.print(Panel(f"[bold cyan]{self.role}: Reviewing Hive Structure...[/bold cyan]"))
        
        # 1. Introspection
        structure = Introspector.scan_hive_structure()
        
        # 2. Memory Update
        self.blackboard.add_memory(
            f"Hive Structure Scan: {len(structure)} modules found.", 
            type="long_term"
        )
        
        # 3. Decision (Mock)
        await self.think("Structure looks stable. No architectural rewriting needed.")

    async def analyze_failure(self, signal: Signal):
        error = signal.data.get("error")
        console.print(Panel(f"[bold red]{self.role}: Critical Failure Analysis: {error}[/bold red]"))
        
        # 1. Compose Context
        ctx = self.context_composer.compose_context(self.role, focus="bug_fix")
        
        # 2. Think (Escalation Matrix L3)
        diagnosis = await self.think(f"Is this a code bug or design flaw? Error: {error}", context=ctx)
        
        # 3. Act -> Delegate to Evolution Chamber or Coder or Human
        if "design" in diagnosis.lower():
            console.log(f"[cyan]{self.role}: Design flaw detected. Triggering Evolution.[/cyan]")
            # In a real system, this would emit EVOLUTION_TRIGGER
        elif "deadlock" in str(error).lower():
            console.log(f"[red]{self.role}: DEADLOCK CONFIRMED. Escalating to L4 (Human).[/red]")
            # Emit notification or stop system
        else:
            console.log(f"[cyan]{self.role}: Code bug detected. Delegating to Coder.[/cyan]")
            # self.blackboard.add_task(f"Fix bug: {error}")
