# HiveBeast/skills/git_ops.py
import subprocess
from rich.console import Console

console = Console()

class GitSkill:
    """
    Skill for version control operations.
    """
    @staticmethod
    def commit_changes(message: str) -> bool:
        try:
            subprocess.run(["git", "add", "."], check=True, capture_output=True)
            subprocess.run(["git", "commit", "-m", message], check=True, capture_output=True)
            console.log(f"[green]Committed: {message}[/green]")
            return True
        except subprocess.CalledProcessError as e:
            console.log(f"[yellow]Git commit failed (maybe nothing to commit): {e}[/yellow]")
            return False

    @staticmethod
    def get_status() -> str:
        res = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True)
        return res.stdout
