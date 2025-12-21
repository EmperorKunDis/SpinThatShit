I've created the file `src/renderer/utils/constants.ts` for the HiveBeast Control Center. The file includes:

**Application Constants:**
- App metadata (name, version, description)

**Agent System:**
- Agent types (planner, coder, architect, reviewer, tester, debugger, documenter, conductor)
- Type labels and neon color mappings

**Status System:**
- Status values (idle, pending, running, completed, failed, etc.)
- Status labels and color mappings

**Task Priorities:**
- Priority levels with labels and weights

**Layout:**
- Header, sidebar, and content dimensions matching the design system

**IPC Channels:**
- Electron IPC channel names for store, agent, task, blackboard, synapse, and window operations

**Activity Events:**
- Event types for the activity log with icon mappings

**Navigation:**
- Route paths and labels for the application

**Storage:**
- Local storage key constants

**API & WebSocket:**
- Backend API endpoints
- WebSocket event names

**Utility:**
- Regex patterns for validation
- Error codes with messages