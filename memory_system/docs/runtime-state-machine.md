# Runtime State Machine

This document defines the runtime state machine for the memory system processing flow. It models the system as a set of discrete states and the transitions between them triggered by events or completion of steps. No implementation details or code are included.

## States

| State | Description |
|-------|-------------|
| **IDLE** | System is ready, waiting for a new user message. No processing in progress. |
| **RECEIVING_MESSAGE** | The user message has been received by the Orchestrator; initial validation occurring. |
| **ORCHESTRATING** | Orchestrator is determining the intent and producing an orchestration plan. |
| **PLANNING** | Planner Agent is creating a detailed execution plan based on the orchestration plan. |
| **RETRIEVING** | Memory Retrieval engine is querying the memory store for relevant memories. |
| **COMPOSING** | Context Composer is formatting retrieved memories into LLM‑usable context. |
| **REFLECTING** | Reflection Engine is analyzing feedback (if any) and generating importance/confidence signals. |
| **GOVERNING** | Governance Layer is validating memory objects, applying policies, and creating audit logs. |
| **GENERATING** | Response Generator is invoking the LLM to produce the final answer using the composed context. |
| **RESPONDING** | UI is rendering the AI's response in the chat interface. |
| **ERROR** | An unexpected failure occurred; system is in a safe state awaiting user action or reset. |
| **COMPLETED** | The full flow has finished successfully; system returns to IDLE for the next message. |

## Transitions

| From State | Trigger / Event | To State | Notes |
|------------|-----------------|----------|-------|
| IDLE | User message received (via UI send) | RECEIVING_MESSAGE | Message captured from chat input. |
| RECEIVING_MESSAGE | Input validated (userId, message non‑empty) | ORCHESTRATING | If validation fails, transition to ERROR. |
| ORCHESTRATING | Orchestration plan produced | PLANNING | If orchestrator fails, transition to ERROR. |
| PLANNING | Execution plan produced | RETRIEVING | If planner fails, transition to ERROR. |
| RETRIEVING | Retrieval completed (list returned, possibly empty) | COMPOSING | If retrieval throws unrecoverable error, transition to ERROR. |
| COMPOSING | Context composed (string produced) | REFLECTING | If composition fails (e.g., invalid hint), transition to ERROR. |
| REFLECTING | Reflection signals generated (list, possibly empty) | GOVERNING | If reflection engine errors, transition to ERROR (but could also allow pass‑through; we treat as error for safety). |
| GOVERNING | Governance decision made (ALLOW/DENY/MODIFY) and audit log written | GENERATING | If validation/policy fails leading to DENY and no memory to store, still proceed to generation (context already composed). If governance errors, transition to ERROR. |
| GENERATING | LLM response received | RESPONDING | If LLM fails or times out, transition to ERROR (fallback response could be modeled as a separate path; for simplicity we treat as error). |
| RESPONDING | Response rendered in UI | COMPLETED | UI update successful. |
| COMPLETED | Ready for next message | IDLE | System resets. |
| ANY_STATE | Unexpected exception or timeout | ERROR | Global error handler. |
| ERROR | User attempts to send new message or system reset | IDLE | After error, user can retry; system clears error state. |
| ERROR | Admin intervention (not modeled) | IDLE | For completeness. |

## State Diagram (Textual)

```
[IDLE] --user msg--> [RECEIVING_MESSAGE] --valid--> [ORCHESTRATING]
                                   \--invalid--> [ERROR]
[ORCHESTRATING] --plan--> [PLANNING]
                     \--fail--> [ERROR]
[PLANNING] --exec plan--> [RETRIEVING]
                \--fail--> [ERROR]
[RETRIEVING] --done--> [COMPOSING]
               \--error--> [ERROR]
[COMPOSING] --context--> [REFLECTING]
              \--error--> [ERROR]
[REFLECTING] --signals--> [GOVERNING]
               \--error--> [ERROR]
[GOVERNING] --decision--> [GENERATING]
               \--error--> [ERROR]
[GENERATING] --llm resp--> [RESPONDING]
                \--error--> [ERROR]
[RESPONDING] --rendered--> [COMPLETED]
                 \--error--> [ERROR]
[COMPLETED] --> [IDLE]
[ERROR] --retry/reset--> [IDLE]
```

## Concurrency & Reentrancy

- The state machine is **single‑threaded per conversation**; only one message flow proceeds at a time for a given `userId`/`sessionId`.
- Multiple users can have independent state machine instances running concurrently (isolated by userId).
- The system does not allow re‑entering a state while already in it (e.g., a second message cannot start ORCHESTRATING while the first is still in RETRIEVING).

## UI Visibility per State (Optional Mapping)

| State | Primary UI Indication |
|-------|-----------------------|
| IDLE | Chat input ready, no activity indicators. |
| RECEIVING_MESSAGE | Transient "thinking..." spinner may appear. |
| ORCHESTRATING | Agent Activity Panel shows "Orchestrating user intent". |
| PLANNING | Agent Activity Panel shows "Planning execution steps". |
| RETRIEVING | Agent Activity Panel shows "Retrieving memories"; Retrieval Context Viewer may show loading. |
| COMPOSING | Agent Activity Panel shows "Composing context". |
| REFLECTING | Agent Activity Panel shows "Reflecting on feedback"; Reflection Panel may update. |
| GOVERNING | Agent Activity Panel shows "Applying governance policies"; Governance Status Panel may update. |
| GENERATING | Agent Activity Panel shows "Generating response". |
| RESPONDING | AI message bubble appears in chat; typing indicator stops. |
| COMPLETED | System idle; ready for next input. |
| ERROR | Error message displayed in chat (fallback); Agent Activity Panel shows error details. |

## Failure Handling Summary

- Any transition to **ERROR** halts the current flow.
- From ERROR, the only path forward is back to IDLE (via user retry or system reset), ensuring no stale processing blocks new messages.
- Specific failure modes per step are detailed in `runtime-sequence.md`; they trigger the error transition.

-- End of Runtime State Machine --