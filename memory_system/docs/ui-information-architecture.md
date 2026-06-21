# UI Information Architecture

This document describes the high-level structure and organization of the ChatGPT-style interface for the memory system. It defines the screens, their purpose, and how users navigate between them. No implementation details or frontend code are included.

## Screens Overview

The interface consists of eight primary screens, accessible via a persistent sidebar navigation. The main chat interface occupies the central panel, while auxiliary panels can be toggled or viewed in dedicated screens.

| Screen | Purpose | Access Method |
|--------|---------|---------------|
| Chat Interface | Primary conversational interface for user-AI interaction. | Default landing page; always accessible via main panel. |
| Agent Activity Panel | Displays real-time background operations, tool usage, and agent reasoning steps. | Toggleable sidebar pane or dedicated screen via navigation. |
| Memory Panel | Browse, search, inspect, and manage stored memories (user-specific). | Navigation item in sidebar; opens dedicated screen. |
| Retrieval Context Viewer | Shows memories retrieved for the last query, scoring details, and retrieval metadata. | Accessible from chat interface (context button) or navigation. |
| Reflection Panel | Displays learning signals, memory updates from feedback, and model improvement insights. | Navigation item in sidebar. |
| Governance Status Panel | Shows policy decisions, audit logs, compliance status, and system safety metrics. | Navigation item in sidebar. |
| Analytics Dashboard | Visualizes system performance metrics (latency, hit rates, resource usage). | Navigation item in sidebar. |
| Conversation History | Archive of past conversations with search, filtering, and replay capabilities. | Navigation item in sidebar. |

## Navigation Structure

- **Persistent Sidebar**: Collapsible navigation menu with icons and labels for each screen (except Chat Interface, which is the main panel).
- **Main Panel**: 
  - By default, displays the Chat Interface.
  - When an auxiliary screen is selected from the sidebar, it replaces the Chat Interface in the main panel.
  - The Chat Interface can be restored by selecting it from the sidebar or closing auxiliary screens.
- **Auxiliary Panels (Optional)**: 
  - The Agent Activity Panel can be toggled as a collapsible pane alongside the Chat Interface (similar to a side drawer) without replacing the main panel.
  - Other panels are strictly dedicated screens (full main panel) to avoid clutter.

## Data Flow & Refresh

- All screens pull data directly from the memory system's public APIs (or mock equivalents in demo).
- Screens subscribe to real-time updates where applicable (e.g., Agent Activity Panel, Memory Panel) via event streaming or polling.
- Manual refresh buttons are provided on screens where real-time subscription is not feasible.

## Mock vs Real Data Boundaries

- In the demo phase, the following screens will use **real data** from the in-memory implementation:
  - Chat Interface (conversation flow)
  - Memory Panel (stored memories)
  - Retrieval Context Viewer (last retrieval results)
  - Reflection Panel (feedback signals)
  - Governance Status Panel (validation and audit log entries)
  - Analytics Dashboard (basic counters: stores, retrievals, updates)
- The following screens will use **mocked or simulated data** due to deferred components:
  - Agent Activity Panel (simulated tool calls and reasoning steps)
  - Conversation History (simulated past conversations beyond the demo session)

-- End of Information Architecture --