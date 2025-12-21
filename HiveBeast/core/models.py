# HiveBeast/core/models.py
from pydantic import BaseModel, Field
from typing import List, Dict, Optional, Literal
from datetime import datetime
import uuid

class Task(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    title: str
    status: Literal['pending', 'in_progress', 'review', 'done', 'failed'] = 'pending'
    priority: Literal['low', 'medium', 'high', 'critical'] = 'medium'
    assigned_to: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.now)

class MemoryItem(BaseModel):
    content: str
    type: Literal['short_term', 'long_term', 'fact', 'decision']
    created_at: datetime = Field(default_factory=datetime.now)
    tags: List[str] = []

class Memory(BaseModel):
    short_term: List[MemoryItem] = [] # Recent events/logs
    long_term: Dict[str, str] = {}    # Key-value facts (Architecture, Tech Stack)
    artifacts: Dict[str, str] = {}    # File summaries

class ProjectState(BaseModel):
    """Hlavní paměťová struktura (Snapshot stavu projektu)"""
    project_name: str
    active_phase: str = "initialization"
    tasks: List[Task] = []
    repository_path: str = "./"
    
    # The Brain
    memory: Memory = Field(default_factory=Memory)
    
    class Config:
        arbitrary_types_allowed = True