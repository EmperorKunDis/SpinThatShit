# HiveBeast/core/synapse.py
import asyncio
from enum import Enum
from typing import Callable, List, Dict, Any
from rich.console import Console

console = Console()

class SignalType(Enum):
    SYSTEM_BOOT = "SYSTEM_BOOT"
    TASK_CREATED = "TASK_CREATED"
    TASK_ASSIGNED = "TASK_ASSIGNED"
    AGENT_THOUGHT = "AGENT_THOUGHT" # Logování myšlenek
    WORK_COMPLETED = "WORK_COMPLETED"
    ERROR_DETECTED = "ERROR_DETECTED"
    SHUTDOWN = "SHUTDOWN"

class Signal:
    def __init__(self, type: SignalType, data: Dict[str, Any] = None, source: str = "System"):
        self.type = type
        self.data = data or {}
        self.source = source

    def __repr__(self):
        return f"<Signal {self.type.value} from {self.source}>"

class Synapse:
    """Event Bus - Centrální nervová soustava"""
    def __init__(self):
        self._subscribers: Dict[SignalType, List[Callable]] = {}
        self._history: List[Signal] = []

    def subscribe(self, signal_type: SignalType, callback: Callable):
        """Agent se přihlásí k odběru určitého typu signálu"""
        if signal_type not in self._subscribers:
            self._subscribers[signal_type] = []
        self._subscribers[signal_type].append(callback)
        console.log(f"[dim]Synapse: Listener registered for {signal_type.value}[/dim]")

    async def broadcast(self, signal: Signal):
        """Vysle signál do celého systému"""
        # Logování pro debug
        color = "red" if signal.type == SignalType.ERROR_DETECTED else "cyan"
        console.print(f"[{color}]⚡ SYNAPSE SIGNAL: {signal.type.value} | Source: {signal.source}[/{color}]")
        
        self._history.append(signal)
        
        if signal.type in self._subscribers:
            # Spustíme všechny listenery asynchronně
            tasks = [func(signal) for func in self._subscribers[signal.type]]
            await asyncio.gather(*tasks)