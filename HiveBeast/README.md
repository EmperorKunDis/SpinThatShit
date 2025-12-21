# 🦋 HiveBeast: The Bio-Digital Development Organism

> *"It's not a script. It's a living system."*

**HiveBeast** is a next-generation AI orchestration kernel designed to replace linear, fragile automation scripts with a robust, event-driven biological architecture. It behaves less like a computer program and more like a digital hive.

---

## ❓ The "W" Questions

### **What is it?**

A Multi-Agent System (MAS) based on the **Actor Model** and **Blackboard Pattern**. It consists of independent "Organs" (Agents) that communicate via a central "Nervous System" (Synapse) and share memory through a "Brain" (Blackboard).

### **Why was it built?**

Traditional automation scripts (`spin.py`) are:

- **Fragile**: One error stops the whole process.
- **Blind**: The orchestrator doesn't know what agents are thinking.
- **Linear**: Cannot handle parallel tasks or unexpected events.
- **Static**: Cannot improve its own code.

HiveBeast is **Self-Healing**, **Asynchronous**, and **Introspective**.

### **How does it work?**

1. **Nucleus**: The heart (Event Loop). Keeps the system alive.
2. **Synapse**: The nerves. Broadcasts signals (`TASK_CREATED`, `ERROR_DETECTED`) to all organs.
3. **Blackboard**: The memory. A thread-safe shared state storing Tasks, Knowledge (Short/Long term), and Artifacts.
4. **Organs**: Specialized agents (`Planner`, `Coder`, `Architect`) that listen for signals and act autonomously.
5. **Evolution Chamber**: The immune system. Detects errors, reads its own source code, and uses LLMs to hot-patch bugs at runtime.

### **Where does it live?**

In the `HiveBeast/` directory. It is self-contained but can reach out to modify any part of your codebase via its Tooling system.

### **When to use it?**

Use HiveBeast when you need:

- **Autonomous Development**: "Build me a website" (Planner -> Architect -> Coder).
- **Self-Maintaining Systems**: Long-running processes that need to fix themselves if they crash.
- **Complex Refactoring**: When multiple files need to be changed in a coordinated way.

---

## 🕹️ User Guide

### 📦 Install

HiveBeast requires Python 3.11+ and a few modern libraries.

```bash
# 1. Create a virtual environment (Recommended)
python3 -m venv venv
source venv/bin/activate

# 2. Install dependencies
pip install pydantic rich asyncio
```

### 🚀 Start (Run)

To wake the beast and start the lifecycle:

```bash
python3 -m HiveBeast.main
```

*The system will boot, the Planner will scan the project, and the Coder will start executing initial tasks.*

### 🔄 Reset

To wipe the memory and start fresh (lobotomy):

```bash
# Clear generated outputs/artifacts
rm -rf generated_output/*

# (Future) If persistence is enabled, delete state file
# rm HiveBeast/data/hive_state.json
```

### ⏯️ Resume

Currently, HiveBeast runs in-memory. To "resume" work, you simply **Start** it again. The `PlannerAgent` is designed to be idempotent—it checks the Blackboard/Filesystem before creating new tasks.

*Future Update: When `hive_state.json` persistence is enabled, running `python -m HiveBeast.main` will automatically load the previous state.*

### 🧬 Evolution (Self-Test)

To verify the self-healing capabilities (Evolution Chamber):

```bash
python3 -m verify_evolution
```

*This sends a fake `ERROR_DETECTED` signal. You will see the Evolution Chamber wake up, analyze the error, and propose a code fix.*

---

## 🏗️ Architecture Map

```text
HiveBeast/
├── core/                   # The Vital Organs
│   ├── nucleus.py          # Main Event Loop
│   ├── blackboard.py       # Shared Memory (ProjectState, Tasks)
│   ├── synapse.py          # Event Bus (Signals)
│   ├── memory.py           # Context Composer (The Brain)
│   └── tools.py            # Hands (Filesystem access)
├── agents/                 # The Workers (Organs)
│   ├── base.py             # DNA (Base Class)
│   ├── planner.py          # Strategy
│   ├── coder.py            # Implementation
│   └── architect.py        # Vision & Structure
├── evolution/              # The Reproductive System
│   ├── chamber.py          # Mutation Logic
│   └── introspector.py     # Self-Scanner
└── main.py                 # The Spark of Life
```
