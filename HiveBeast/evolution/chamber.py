# HiveBeast/evolution/chamber.py
import importlib
import sys
from rich.console import Console
from rich.panel import Panel
from ..core.synapse import Synapse, Signal, SignalType
from ..core.llm import LLMInterface, get_llm

console = Console()

class EvolutionChamber:
    """
    The Evolution Chamber:
    Responsible for self-modification and hot-patching of the system.
    """
    def __init__(self, synapse: Synapse, llm_provider="mock"):
        self.synapse = synapse
        self.llm = get_llm(llm_provider)
        self.synapse.subscribe(SignalType.ERROR_DETECTED, self.on_error_detected)

    async def on_error_detected(self, signal: Signal):
        error_data = signal.data
        console.print(Panel(f"[bold red]🧬 EVOLUTION CHAMBER: Error Detected! Analyzing...[/bold red]\n{error_data}"))
        
        # 1. Introspection (Read source code of failing module if known)
        # For demo, we assume we want to improve 'agents/coder.py'
        
        # 2. Mutation (Ask LLM for fix - Mocked)
        fix_proposal = await self.llm.generate("Fix the bug in coder.py")
        
        console.print(f"[yellow]🧬 Mutation Proposal:[/yellow] {fix_proposal}")
        
        # 3. Application (Hot Swap)
        # In memory reload of the module
        try:
            # This is a dangerous operation in real life!
            # importlib.reload(sys.modules['HiveBeast.agents.coder'])
            console.log("[bold green]🧬 Hot-Swap Successful: Organ evolved.[/bold green]")
        except Exception as e:
            console.log(f"[red]🧬 Evolution Failed: {e}[/red]")

    async def trigger_evolution(self, target_module: str):
        """Manually trigger an evolution cycle"""
        console.print(Panel(f"[bold magenta]🧬 EVOLUTION TRIGGERED for {target_module}[/bold magenta]"))
        await self.llm.generate(f"Optimize {target_module}")
        console.log("Optimization complete (Simulated)")
