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
    async def generate(self, prompt: str, system_prompt: str = "") -> str:
        import subprocess
        
        full_prompt = f"{system_prompt}\n\n{prompt}" if system_prompt else prompt
        
        # Use --print for non-interactive output mode
        cmd = ['claude', '--print', '--dangerously-skip-permissions', full_prompt]
        
        console.log(f"[dim]🤖 Claude CLI processing...[/dim]")
        
        try:
            # Run blocking signal in executor to not freeze asyncio loop
            process = await asyncio.create_subprocess_exec(
                *cmd,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE
            )
            stdout, stderr = await process.communicate()
            
            if process.returncode != 0:
                err_msg = stderr.decode().strip()
                console.log(f"[red]Claude CLI Error: {err_msg}[/red]")
                return f"Error: {err_msg}"
                
            response = stdout.decode().strip()
            return response
            
        except Exception as e:
            console.log(f"[red]LLM Exception: {e}[/red]")
            return f"Error calling Claude: {str(e)}"

# Factory
def get_llm(provider: str = "mock") -> LLMInterface:
    if provider == "mock":
        return MockLLM()
    elif provider == "claude":
        return ClaudeCLI_LLM()
    # elif provider == "litellm": return LiteLLMAdapter()
    return MockLLM()
