# verify_evolution.py
import asyncio
from HiveBeast.core.synapse import Synapse, Signal, SignalType
from HiveBeast.evolution.chamber import EvolutionChamber
from rich.console import Console

console = Console()

async def test_evolution():
    console.log("[bold cyan]🧪 Testing Evolution Chamber...[/bold cyan]")
    
    synapse = Synapse()
    # Initialize Chamber
    chamber = EvolutionChamber(synapse, llm_provider="mock")
    
    # Trigger Error Signal
    error_signal = Signal(SignalType.ERROR_DETECTED, {"error": "SyntaxError in agents/coder.py", "traceback": "..."})
    await synapse.broadcast(error_signal)
    
    # We expect the chamber to log "Mutation Proposal"
    console.log("[green]✅ Signal sent. Check logs for mutation proposal.[/green]")

if __name__ == "__main__":
    asyncio.run(test_evolution())
