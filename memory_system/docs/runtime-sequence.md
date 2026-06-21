# Runtime Sequence Flow

This document describes the end-to-end runtime system flow for processing a user message through the memory system architecture. Each step defines its input, output, dependencies, failure modes, and UI visibility. No implementation details or code are included.

## Flow Overview
User Message → Orchestrator → Planner Agent → Memory Retrieval → Context Composer → Reflection → Governance → Response Generator → UI

---

### 1. Orchestrator
- **Input**: Raw user message (text), userId, sessionId, conversation context flags (e.g., isExplicitFeedback).
- **Output**: Orchestration plan (structured intent: e.g., `STORE_MEMORY`, `RETRIEVE_AND_COMPOSE`, `PROVIDE_FEEDBACK`) and extracted parameters (user message, userId, sessionId, etc.).
- **Dependencies**: 
  - None (entry point). Relies on configuration for routing rules.
- **Failure Modes**:
  - Invalid input (missing userId or message) → returns error orchestrator plan.
  - Internal routing logic failure → defaults to safe `RETRIEVE_AND_COMPOSE` plan.
- **UI Visibility**: 
  - Not directly visible; appears in Agent Activity Panel as "Orchestrating user intent".

---

### 2. Planner Agent
- **Input**: Orchestration plan and parameters from Orchestrator.
- **Output**: Detailed execution plan (sequence of atomic steps with data dependencies) e.g., 
  - For `RETRIEVE_AND_COMPOSE`: [Retrieve Memories, Compose Context, Generate Response].
  - For `STORE_MEMORY`: [Capture Turn, Evaluate Importance, Store Memory].
  - For `PROVIDE_FEEDBACK`: [Capture Feedback, Analyze Feedback, Update Memory].
- **Dependencies**: 
  - Orchestrator output.
  - Knowledge of available agents/tools (Memory Layer, Retrieval Engine, etc.).
- **Failure Modes**:
  - Unknown plan type → returns error plan.
  - Planner logic failure → defaults to minimal plan: [Retrieve Memories, Compose Context].
- **UI Visibility**: 
  - Visible in Agent Activity Panel as "Planning execution steps".

---

### 3. Memory Retrieval
- **Input**: 
  - userId, 
  - query text (from user message or planner), 
  - limit (default 10), 
  - minImportance (optional, from governance or planner).
- **Output**: List of MemoryObjects (id, userId, type, content, importance, confidence, source, timestamps, accessCount) ranked by relevance score.
- **Dependencies**: 
  - Memory Layer API (`queryMemories` or equivalent).
  - Retrieval Engine (keyword/vector/graph subsystems).
- **Failure Modes**:
  - Storage failure (e.g., mock DB error) → returns empty list and logs error.
  - Query timeout → returns partial results if available, else empty list.
  - Unauthorized access (userId mismatch) → returns empty list and logs security event.
- **UI Visibility**: 
  - Results appear in Retrieval Context Viewer (modal or panel).
  - Activity shown in Agent Activity Panel as "Retrieving memories".

---

### 4. Context Composer
- **Input**: 
  - Retrieved MemoryObjects (from Memory Retrieval).
  - userId (for scoping, though already filtered).
  - maxTokens (configurable, e.g., 200).
  - formatHint ("bullet" or "paragraph").
- **Output**: Formatted context string (plain text) ready for LLM prompt insertion.
- **Dependencies**: 
  - None beyond input data; uses simple formatting/truncation logic.
- **Failure Modes**:
  - Invalid formatHint → defaults to "bullet".
  - maxTokens <=0 → returns empty string.
  - MemoryObject missing required fields → skips that memory and continues.
- **UI Visibility**: 
  - The composed context is not shown directly to user but is used internally.
  - Visible in Retrieval Context Viewer as part of the context preview (if implemented).
  - Agent Activity Panel shows "Composing context".

---

### 5. Reflection
- **Input**: 
  - userId, 
  - feedback type and content (if any, from user message or system), 
  - list of related MemoryObject IDs (from planner or context), 
  - LLM output (if available, from Response Generator stage – note: in strict sequence Reflection precedes Response Generator; however, reflection can also occur post-response using user feedback. For this flow we assume reflection on user-provided feedback only; if no feedback, this step is a pass-through.)
- **Output**: 
  - Reflection signals list: each signal includes memoryId, importanceDelta, confidenceDelta, correction text (optional), reason.
  - Updated MemoryObject fields (importance, confidence) if applicable.
- **Dependencies**: 
  - Reflection Engine API (`analyzeFeedback`).
  - Memory Layer API (`updateMemory`) to apply signals (may be called by Reflection or later by Governance).
- **Failure Modes**:
  - Invalid feedback → returns empty signal list.
  - Reflection engine error → logs and returns empty signals; no memory updates.
  - Memory update failure (validation) → signal is discarded, error logged.
- **UI Visibility**: 
  - Signals appear in Reflection Panel.
  - Activity shown in Agent Activity Panel as "Reflecting on feedback".

---

### 6. Governance
- **Input**: 
  - MemoryObject(s) to be stored or updated (from earlier steps or reflection).
  - userId (for ownership check).
  - operation type (`STORE`, `UPDATE`, `DELETE`).
  - policy context (e.g., decay parameters, consent flags).
- **Output**: 
  - Governance decision: 
    - `ALLOW` (with possibly sanitized memory), 
    - `DENY` (with reason), 
    - `MODIFY` (with modified memory).
  - Audit log entry (created regardless of decision).
- **Dependencies**: 
  - Governance Layer API (`validateMemory`, `applyPolicy`, `auditLog`).
  - Memory Layer (for actual store/update/delete if allowed).
- **Failure Modes**:
  - Validation failure (e.g., importance out of range, empty source) → returns DENY with reason.
  - Policy error (e.g., applyPolicy crash) → defaults to DENY and logs.
  - Audit logging failure → operation proceeds but error logged to console (non‑blocking).
- **UI Visibility**: 
  - Decisions and audit logs appear in Governance Status Panel.
  - Agent Activity Panel shows "Applying governance policies".

---

### 7. Response Generator
- **Input**: 
  - Composed context string (from Context Composer).
  - userId, sessionId (for personalization).
  - Original user message (for fallback).
  - Optional: instructions/tone from planner.
- **Output**: 
  - AI-generated response text (plain text).
- **Dependencies**: 
  - LLM integration (outside scope of memory system; treated as black box).
  - Assume LLM is available and returns a string.
- **Failure Modes**:
  - LLM unavailable or times out → returns fallback response: "I'm unable to generate a response at the moment."
  - Empty context → LLM still called with just user message (no memory augmentation).
- **UI Visibility**: 
  - The final response is displayed in the Chat Interface as the AI's message bubble.
  - Agent Activity Panel shows "Generating response".

---

### 8. UI (Chat Interface)
- **Input**: 
  - AI-generated response text (from Response Generator).
  - Optionally, metadata to display (e.g., response timestamp).
- **Output**: 
  - Rendered chat bubble added to the MessageList.
  - UI scrolls to show latest message.
- **Dependencies**: 
  - Frontend framework (not detailed).
  - ChatInput component cleared after send.
- **Failure Modes**: 
  - UI rendering error → error boundary shows message; user can retry.
- **UI Visibility**: 
  - This is the primary user‑facing output.
  - The entire flow is reflected in various panels (Activity, Retrieval Context, Reflection, Governance) as described.

--- 

## Summary of UI Visibility per Step
| Step | UI Visibility |
|------|---------------|
| Orchestrator | Agent Activity Panel (orchestrating) |
| Planner Agent | Agent Activity Panel (planning) |
| Memory Retrieval | Retrieval Context Viewer (results), Agent Activity Panel (retrieving) |
| Context Composer | Retrieval Context Viewer (context preview), Agent Activity Panel (composing) |
| Reflection | Reflection Panel (signals), Agent Activity Panel (reflecting) |
| Governance | Governance Status Panel (decision/audit), Agent Activity Panel (governance) |
| Response Generator | Agent Activity Panel (generating) |
| UI (Chat Interface) | Main chat bubble display |

-- End of Runtime Sequence Flow --