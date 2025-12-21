# HiveBeast/core/tools.py
import os
from typing import Dict, Any, Callable, List
from pydantic import BaseModel
from rich.console import Console

console = Console()

class ToolResult(BaseModel):
    success: bool
    output: str
    error: str = ""

class BaseTool:
    name: str = "base_tool"
    description: str = "Base tool"

    def execute(self, **kwargs) -> ToolResult:
        raise NotImplementedError

class FileReadTool(BaseTool):
    name = "read_file"
    description = "Reads content of a file"

    def execute(self, path: str) -> ToolResult:
        try:
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
            return ToolResult(success=True, output=content)
        except Exception as e:
            return ToolResult(success=False, output="", error=str(e))

class FileWriteTool(BaseTool):
    name = "write_file"
    description = "Writes content to a file"

    def execute(self, path: str, content: str) -> ToolResult:
        try:
            # Ensure directory exists
            os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)
            console.log(f"[green]💾 Wrote to {path}[/green]")
            return ToolResult(success=True, output=f"File {path} written successfully.")
        except Exception as e:
            return ToolResult(success=False, output="", error=str(e))

class ToolRegistry:
    """Central registry for available tools"""
    def __init__(self):
        self.tools: Dict[str, BaseTool] = {}
        self.register(FileReadTool())
        self.register(FileWriteTool())

    def register(self, tool: BaseTool):
        self.tools[tool.name] = tool

    def get_tool(self, name: str) -> BaseTool:
        return self.tools.get(name)
    
    def list_tools(self) -> List[Dict[str, str]]:
        return [{"name": t.name, "description": t.description} for t in self.tools.values()]

# Global instance
registry = ToolRegistry()
