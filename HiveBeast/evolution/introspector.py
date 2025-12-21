# HiveBeast/evolution/introspector.py
import inspect
import sys
import os
from typing import Dict
from rich.console import Console

console = Console()

class Introspector:
    """
    The Self-Awareness Module.
    Allows the Hive to read its own source code and biological structure.
    """
    
    @staticmethod
    def get_agent_source(agent_name: str) -> str:
        """Reads the source code of an agent class"""
        # Mapping names to modules (would be dynamic in full version)
        if agent_name.lower() == "coder":
            from ..agents import coder
            return inspect.getsource(coder)
        elif agent_name.lower() == "planner":
            from ..agents import planner
            return inspect.getsource(planner)
        return "# Source not found"

    @staticmethod
    def scan_hive_structure(root_path: str = "./HiveBeast") -> Dict[str, list]:
        """Maps the physical structure of the Hive"""
        structure = {}
        for root, dirs, files in os.walk(root_path):
            rel_path = os.path.relpath(root, ".")
            if "__pycache__" in rel_path: continue
            
            clean_files = [f for f in files if not f.endswith('.pyc') and not f.startswith('.')]
            if clean_files:
                structure[rel_path] = clean_files
        
        console.log(f"[dim]🔍 Introspector scanned {len(structure)} organs.[/dim]")
        return structure
