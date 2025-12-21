# HiveBeast/core/memory.py
from .blackboard import Blackboard
from typing import List, Dict

class ContextComposer:
    """
    The Brain's filter: Assembles the most relevant context for an agent.
    Solves the 200k token limit by selecting only what is needed.
    """
    def __init__(self, blackboard: Blackboard):
        self.blackboard = blackboard

    def compose_context(self, agent_role: str, focus: str = "general") -> str:
        """
        Builds a context string for the LLM.
        
        Args:
            agent_role: The role (e.g. "Coder") to tailor context for.
            focus: Specific area of focus (e.g. "task_123" or "bug_fix")
        """
        memory = self.blackboard.state.memory
        
        # 1. Long Term Knowledge (Always useful)
        context = "## Project Knowledge\n"
        for k, v in memory.long_term.items():
            context += f"- **{k}**: {v}\n"
        
        # 2. Short Term Memory (Recent events)
        context += "\n## Recent Events\n"
        for item in memory.short_term[-10:]: # Last 10 events
            context += f"- [{item.created_at.strftime('%H:%M:%S')}] {item.content}\n"
            
        # 3. Role-Specific Context
        if agent_role == "Coder":
            context += "\n## Coding Guidelines\n- Use Python 3.11+\n- Use Pydantic models\n"
        elif agent_role == "Architect":
            context += "\n## Architecture Rules\n- Maintain Event-Driven pattern\n"
            
        return context

    def summary(self) -> str:
        return f"Memory Stats: {len(self.blackboard.state.memory.short_term)} short-term, {len(self.blackboard.state.memory.long_term)} facts."
