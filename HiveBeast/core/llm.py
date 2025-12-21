# HiveBeast/core/llm.py
import asyncio
from typing import List, Dict, Any, Optional
from abc import ABC, abstractmethod
from rich.console import Console

console = Console()

class LLMInterface(ABC):
    """Abstract interface for LLM providers"""
    
    @abstractmethod
    async def generate(self, prompt: str, system_prompt: str = "") -> str:
        pass

class MockLLM(LLMInterface):
    """Mock LLM for testing without API costs"""
    async def generate(self, prompt: str, system_prompt: str = "") -> str:
        console.log("[dim]🤖 MockLLM thinking...[/dim]")
        await asyncio.sleep(1)
        # Simple heuristic responses based on prompt keywords
        if "analyze" in prompt.lower() or "plan" in prompt.lower():
            return "Based on the analysis, we should proceed with Phase 1..."
        return "I am a mock agent and I approve this message."

class ClaudeCLI_LLM(LLMInterface):
    """Adapter for existing Claude Code CLI"""
    # TODO: Implement subprocess call to 'claude'
    async def generate(self, prompt: str, system_prompt: str = "") -> str:
        raise NotImplementedError("Claude CLI integration not yet ported")

# Factory
def get_llm(provider: str = "mock") -> LLMInterface:
    if provider == "mock":
        return MockLLM()
    # elif provider == "litellm": return LiteLLMAdapter()
    return MockLLM()
