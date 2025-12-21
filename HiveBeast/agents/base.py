# HiveBeast/agents/base.py
import asyncio
from abc import ABC, abstractmethod
from typing import Dict, Any, List
from ..core.synapse import Synapse, Signal, SignalType
from ..core.blackboard import Blackboard
from ..core.llm import LLMInterface, get_llm
from rich.console import Console
from rich.panel import Panel

console = Console()

class BaseAgent(ABC):
    """
    Bio-Digital Organ: A specialized agent in the Hive.
    
    Attributes:
        role (str): The name/role of the agent (e.g., "Planner").
        synapse (Synapse): Connection to the nervous system.
        blackboard (Blackboard): Connection to shared memory.
        llm (LLMInterface): The brain (Mock, Claude, or GPT).
    """
    
    def __init__(self, role: str, synapse: Synapse, blackboard: Blackboard, llm_provider: str = "mock"):
        self.role = role
        self.synapse = synapse
        self.blackboard = blackboard
        self.llm = get_llm(llm_provider)
        self._setup_listeners()
        console.log(f"[bold cyan]🧬 Agent Born: {self.role}[/bold cyan]")

    def _setup_listeners(self):
        """Register default survival instincts"""
        self.synapse.subscribe(SignalType.SHUTDOWN, self.on_shutdown)
        self.setup_specific_listeners()

    @abstractmethod
    def setup_specific_listeners(self):
        """Define what signals this organ responds to"""
        pass

    @abstractmethod
    async def act(self, signal: Signal):
        """The main reaction loop"""
        pass

    async def think(self, prompt: str, context: str = "") -> str:
        """Consult the LLM"""
        full_prompt = f"Role: {self.role}\nContext: {context}\nTask: {prompt}"
        response = await self.llm.generate(full_prompt)
        
        # Log thought to synapse
        await self.synapse.broadcast(Signal(
            SignalType.AGENT_THOUGHT, 
            {"thought": response[:100] + "..."}, 
            source=self.role
        ))
        return response

    async def on_shutdown(self, signal: Signal):
        console.log(f"[dim]{self.role} is shutting down...[/dim]")
