# HiveBeast/core/watchdog.py
import asyncio
import time
from typing import Dict
from .synapse import Synapse, Signal, SignalType
from rich.console import Console

console = Console()

class Watchdog:
    """
    The System Monitor.
    Detects deadlocks and frozen agents.
    """
    def __init__(self, synapse: Synapse, timeout_seconds: int = 60):
        self.synapse = synapse
        self.timeout = timeout_seconds
        self.last_heartbeat: Dict[str, float] = {}
        self.running = True
        
        # Subscribe to all signals to track activity
        # In a real implementation, agents would emit specific HEARTBEAT signals
        # For now, we assume any signal from an agent is a heartbeat
        self.synapse.subscribe(SignalType.WORK_COMPLETED, self.on_activity)
        self.synapse.subscribe(SignalType.TASK_ASSIGNED, self.on_activity)
        self.synapse.subscribe(SignalType.AGENT_THOUGHT, self.on_activity)

    async def on_activity(self, signal: Signal):
        self.last_heartbeat[signal.source] = time.time()

    async def start_monitoring(self):
        console.log("[bold magenta]🐕 Watchdog started.[/bold magenta]")
        while self.running:
            await asyncio.sleep(5)
            now = time.time()
            
            # Check for silent agents
            for agent, last_time in self.last_heartbeat.items():
                if (now - last_time) > self.timeout:
                    console.log(f"[bold red]🐕 Watchdog Alert: Agent '{agent}' is silent for {int(now - last_time)}s![/bold red]")
                    # Emit deadlock signal?
                    # await self.synapse.broadcast(Signal(SignalType.ERROR_DETECTED, {"error": "Deadlock Detected", "agent": agent}))
