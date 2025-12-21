I've created the comprehensive TypeScript types file at `src/renderer/types/index.ts`. Here's what it includes:

**Design System Types:**
- Color types (NeonColor, VoidColor, StatusColor, TextColor)
- Size and Variant types for component styling

**Agent System Types:**
- AgentType, AgentStatus, Agent, AgentConfig
- SpawnAgentRequest, AgentTypeInfo

**Task System Types:**
- TaskPriority, TaskStatus, Task
- CreateTaskRequest, TaskResult, TaskArtifact, TaskError

**Blackboard & Synapse Types:**
- BlackboardEntry, BlackboardQuery
- SynapseMessage, SynapseSubscription

**Activity/Logging Types:**
- LogLevel, LogEntry
- ActivityEventType, ActivityEvent

**System Metrics Types:**
- SystemMetrics, MetricDataPoint, MetricTrend

**UI Component Props:**
- StatusCardProps, ActionButtonProps, ToggleSwitchProps
- ProgressRingProps, ActivityLogProps, NavigationItemProps

**Electron IPC Types:**
- ElectronStore, ElectronWindow, ElectronAPI

**Settings Types:**
- AppSettings, SettingsSection

**API Response Types:**
- ApiResponse, PaginatedResponse

**Utility Types:**
- DeepPartial, Nullable, Maybe, AsyncCallback, EventHandler

**Constants:**
- IPC_CHANNELS, AGENT_TYPES, STATUS_COLORS