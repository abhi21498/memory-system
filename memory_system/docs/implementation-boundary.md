# Implementation Boundary

This document defines what will be built (coded) in the next 3 hours. It respects the existing architecture; no redesign or new requirements are introduced. Only the components marked as **Fully Implemented Candidate** in the capability matrix will receive functional implementation. All other components will be left as stubs, mocks, or deferred.

## Components to Implement

### 1. Memory System (Memory Layer)
- **Purpose**: Persistent storage of memory objects with per‑user isolation.
- **Implementation**:
  - In‑memory dictionary keyed by `(userId, memoryId)`.
  - `MemoryObject` dataclass with fields: id, userId, type, content, importance (0‑1), confidence (0‑1), source, createdAt, updatedAt, accessCount, lastAccessed.
  - Methods:
    - `storeMemory(memory, userId)` → memoryId (validates userId match, importance range, non‑empty source).
    - `getMemory(memoryId, userId)` → MemoryObject or None.
    - `updateMemory(memoryId, userId, updates)` → bool.
    - `deleteMemory(memoryId, userId)` → bool.
    - `queryMemories(userId, queryText, limit, minImportance)` → list of MemoryObject (simple keyword match).
    - `addMemory(...)` convenience method that generates id and timestamps.
    - `getAllMemoriesForUser(userId)` → list.
    - `forgetMemory(memoryId)` → bool.
    - `decayMemories(decayRate, daysThreshold)` → adjust importance based on lastAccessed/accessCount.
- **Validation**:
  - Importance ∈ [0.0, 1.0].
  - Source non‑empty.
  - Type ∈ allowed enum.
  - userId ownership enforced on all mutating/query operations.

### 2. Retrieval Engine (Retrieval Layer)
- **Purpose**: Retrieve relevant memories for a query.
- **Implementation**:
  - Reuse `queryMemories` from Memory System.
  - Scoring: `score = importance * (1 + log(accessCount+1)) * recencyFactor` where recencyFactor decays with days since lastAccessed.
  - Return top‑k sorted by score.
  - No actual vector or graph search; those subsystems are mocked (always return empty).

### 3. Reflection Engine (Reflection Layer)
- **Purpose**: Derive reinforcement signals from feedback and update memories.
- **Implementation**:
  - `analyzeFeedback(feedbackType, feedbackContent, relatedMemoryIds, llmOutput)` → list of `{memoryId, importanceDelta, confidenceDelta, correction, reason}`.
  - For demo: if feedbackType == "correction" and relatedMemoryIds provided, increase importance by 0.1 (capped at 1.0) and set confidence to 0.9.
  - `updateModel(trainingSignals)` stub (no‑op).

### 4. Governance Layer
- **Purpose**: Enforce policies, validation, audit.
- **Implementation**:
  - `validateMemory(memory, userId, operation)` → `(isValid, reason, sanitizedMemory)`.
    - Checks importance range, source non‑empty, type enum, userId match.
  - `applyPolicy(policyType, context)` → policyResult.
    - Supports `"DECAY"` (calls MemorySystem.decayMemories), `"DATA_MINIMIZATION"` (rejects memories with importance < 0.1), `"CONSENT_CHECK"` (always allow for demo).
  - `auditLog(userId, operation, memoryId, details, outcome)` → logId.
    - Simple in‑memory list of audit entries; returns incremental ID.

### 5. Context Composer (Context Layer)
- **Purpose**: Format retrieved memories for LLM consumption.
- **Implementation**:
  - `composeContext(userId, retrievedMemories, maxTokens, formatHint)` → contextString.
    - Build bullet list: `"- [type] content (source: X)"`.
    - Truncate to `maxTokens` approximated by word count (simple split).
    - Respect `formatHint`: `"bullet"` or `"paragraph"` (join with spaces).

### 6. Chat Interface (UI Visible Only)
- **Purpose**: Demonstrate end‑to‑end flow.
- **Implementation**:
  - Update `demo.py` to use the in‑memory implementations above (no external dependencies).
  - Provide a loop that simulates three conversations as shown in the existing demo, but now backed by the real code.
  - No GUI; console output only.

## What Will NOT Be Built (Stubs / Mocks / Future)

- **Orchestrator**, **Planner Agent**: No code; referenced as future work.
- **Vector Database**: Mocked; retrieval engine skips vector path.
- **Analytics**: Mocked; simple counters printed at demo end.
- Any additional persistence layer (e.g., SQLite, file) beyond the in‑memory store is deferred.

## Verification

- The updated `demo.py` will run end‑to‑end and print:
  - Stored memories with IDs.
  - Retrieved memories ranked by importance/recency.
  - Composed context.
  - Updated importance after feedback.
  - Effects of decay and forgetting.
- No external services or databases are required.

-- End of Implementation Boundary --