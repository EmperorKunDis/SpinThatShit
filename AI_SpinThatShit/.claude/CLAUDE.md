# CLAUDE.md - HiveBeast Rules

> **System Architecture**: "Bio-Digital Organism" (Event-Driven Agent Swarm)
> **Location**: `/Users/martinsvanda/Code/SpinThatShit/HiveBeast`

## 🦋 HiveBeast Principles

1. **Event-Driven**: Agents do not call each other. They emit `Signals` via `Synapse`.
2. **Shared Memory**: All state lives on the `Blackboard`. Agents are stateless calculators.
3. **Self-Healing**: The `EvolutionChamber` hot-patches code at runtime.
4. **Traffic Control**: The `Conductor` assigns tasks based on priority.

## 📂 Project Structure

- `core/`: Nucleus, Synapse, Blackboard, Watchdog, Conductor
- `agents/`: Planner, Coder, Architect (BaseAgent based)
- `evolution/`: Introspector, Chamber
- `skills/`: GitOps, FileSystem

## 🔨 Development Rules

- **Python**: 3.11+, Pydantic models for everything.
- **AsyncIO**: All agent actions are `async`.
- **Imports**: Use relative imports within `HiveBeast`. Run via `python -m HiveBeast.main`.
- **Quality**: All tasks must pass `validators.py` Quality Gates before being marked `done`.

## 🚨 Escalation Matrix

- **L1 (Coder)**: Retries syntax errors.
- **L2 (Conductor)**: Re-assigns stuck tasks.
- **L3 (Architect)**: Fixes design/deadlocks.
- **L4 (Human)**: Notifications for system freeze.

## 🚀 Commands

- **Start**: `python3 -m HiveBeast.main`
- **Verify**: `python3 -m verify_evolution`
