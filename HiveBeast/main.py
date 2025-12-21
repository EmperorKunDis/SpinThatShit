# HiveBeast/main.py
import asyncio
from rich.panel import Panel
from rich.console import Console
from HiveBeast.core.synapse import Synapse, Signal, SignalType
from HiveBeast.core.blackboard import Blackboard

# Import Organs
from HiveBeast.agents.planner import PlannerAgent
from HiveBeast.agents.coder import CoderAgent
from HiveBeast.agents.architect import ArchitectAgent
from HiveBeast.evolution.chamber import EvolutionChamber
from HiveBeast.core.conductor import Conductor
from HiveBeast.core.watchdog import Watchdog

console = Console()

# --- NUCLEUS (Main Loop) ---
async def main():
    console.clear()
    console.print(Panel.fit("[bold white]🦋 HIVE BEAST KERNEL v1.0 (ALIVE)[/bold white]", style="bold blue"))

    # 1. System Initialization
    blackboard = Blackboard(project_name="SpinThatShit Evolution")
    synapse = Synapse()

    # 2. Organ Genesis
    conductor = Conductor(synapse, blackboard)
    watchdog = Watchdog(synapse)
    planner = PlannerAgent(synapse, blackboard, llm_provider="claude")
    coder = CoderAgent(synapse, blackboard, llm_provider="claude")
    architect = ArchitectAgent(synapse, blackboard, llm_provider="claude")
    evolution = EvolutionChamber(synapse, llm_provider="claude")

    # 3. Spark of Life
    console.print("[dim]Nucleus: Sending spark...[/dim]")
    await synapse.broadcast(Signal(SignalType.SYSTEM_BOOT, source="Nucleus"))
    
    # Start Watchdog in background
    asyncio.create_task(watchdog.start_monitoring())

    # 4. Trigger a simulated error to test Evolution Chamber
    # await asyncio.sleep(4)
    # await synapse.broadcast(Signal(SignalType.ERROR_DETECTED, {"error": "IndexError: list index out of range"}, source="Nucleus"))

    # 5. Lifecycle
    try:
        # Keep alive 
        await asyncio.sleep(10)
    except KeyboardInterrupt:
        await synapse.broadcast(Signal(SignalType.SHUTDOWN, source="User"))

    console.print("[dim]Nucleus entering stasis...[/dim]")

if __name__ == "__main__":
    asyncio.run(main())