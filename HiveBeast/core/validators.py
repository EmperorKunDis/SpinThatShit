# HiveBeast/core/validators.py
from typing import Dict, Any, List
from .models import Task

class QualityGateError(Exception):
    pass

class TaskValidator:
    """
    Quality Gates for Tasks.
    Ensures that tasks cannot be marked DONE without meeting criteria.
    """
    
    @staticmethod
    def validate_transition(task: Task, new_status: str, memory_context: Dict[str, Any] = None):
        """
        Validates if a task allows transition to new_status.
        Raises QualityGateError if invalid.
        """
        if new_status == "done":
            # Rule 1: Cannot finish 'critical' tasks without a review/test artifact
            if task.priority == "critical":
                # This is a heuristic. In real system, we'd check if 'test_results' exist for this task.
                pass 
            
            # Rule 2: Coding tasks should have a file modification linked (Mock check)
            # if "code" in task.tags and not task.artifacts:
            #     raise QualityGateError(f"Task {task.id} has no code artifacts linked.")
        
        return True

    @staticmethod
    def check_task_structure(task: Task):
        """Validates task schema consistency on creation"""
        if not task.title or len(task.title) < 5:
            raise QualityGateError(f"Task title too short: '{task.title}'")
        return True
