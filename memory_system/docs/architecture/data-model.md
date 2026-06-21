# Data Model

This document defines the logical data model for the memory system, focusing on entities, attributes, and relationships. It is implementation-agnostic and traces to requirements and invariants.

## Entities

### 1. User
- **Attributes**:
  - userId: string (unique identifier)
  - createdAt: datetime
  - settings: map (optional preferences for memory system, e.g., decay rate)
- **Relationships**:
  - Owns zero or more Memory instances
- **Traces to**:
  - FR8: Prevent cross-user memory leakage (userId scoping)
  - NFR4: Users can inspect and delete memories (implies user-owned memories)
  - I2: Disjoint memory sets per user
  - I8: access_count non-negative (per memory, but user aggregates)

### 2. Memory
- **Attributes**:
  - id: string (unique identifier, e.g., UUID/ULID)
  - userId: string (foreign key to User)
  - type: string (enum: user_preference, long_term_goal, active_project, communication_style, learned_fact, project_knowledge, general)
  - content: string
  - importance: float [0.0, 1.0]
  - confidence: float [0.0, 1.0]
  - source: string (provenance, e.g., conversation ID or summary)
  - createdAt: datetime
  - updatedAt: datetime
  - accessCount: integer (>=0)
  - lastAccessed: datetime (optional, for recency)
- **Constraints (Invariants)**:
  - I1: importance ∈ [0.0, 1.0]
  - I2: No two memories from different users share the same userId scope (enforced via foreign key)
  - I3: source non-empty
  - I4: If forgotten, memory is not accessible (logical deletion)
  - I5: type ∈ {user_preference, long_term_goal, active_project, communication_style, learned_fact, project_knowledge, general}
  - I6: importance > 0 for stored memories (unless temporarily held for scoring)
  - I7: accessedAt ≥ createdAt (if tracked)
  - I8: accessCount ≥ 0 and increments only on retrieval
  - I9: Retrieval never returns another user's memories (enforced via userId in query)
  - I10: Output format composable by LLM (textual content)
- **Relationships**:
  - Belongs to one User
  - May be linked to other Memories via deduplication or versioning (optional)
- **Traces to**:
  - FR1: Capture memories (creates Memory instance)
  - FR2: Classify memories (type attribute)
  - FR3: Decide worth storing (importance)
  - FR4: Persist memories (all attributes stored)
  - FR5: Retrieve relevant memories (query on attributes)
  - FR6: Compose memories (content, type, source)
  - FR7: Forgetting and decay (accessCount, lastAccessed, importance decay)
  - FR9: Provenance and explainability (source, createdAt, updatedAt)
  - FR10: Improve via feedback (importance, confidence updates)
  - NFR1: Retrieval latency <100ms (indexed attributes)
  - NFR2: No cross-user leakage (userId enforcement)
  - NFR3: Memory survives restarts (persistence)
  - NFR4: Inspect/delete (CRUD on Memory)
  - NFR5: Improved answer quality (importance reflects utility)
  - NFR6: Reduced context reconstruction (retrieval avoids repetition)
  - NFR7: Increased user retention (personalization via memories)
  - All invariants I1-I10

### 3. MemoryLink (Optional, for deduplication/versioning)
- **Attributes**:
  - linkId: string
  - sourceMemoryId: foreign key to Memory
  - targetMemoryId: foreign key to Memory
  - linkType: string (e.g., "duplicate", "update", "related")
  - strength: float [0.0, 1.0] (confidence in link)
- **Relationships**:
  - Links two Memory instances
- **Traces to**:
  - MQ7: Deduplication works
  - FR10: Improve through feedback (links can capture relationships)
  - NFR5: Improved answer quality (linking related memories may help)

### 4. AuditLog
- **Attributes**:
  - logId: string
  - userId: string
  - operation: string (e.g., CREATE, READ, UPDATE, DELETE, DECAY, REFLECT_UPDATE)
  - memoryId: string (nullable, for bulk ops)
  - timestamp: datetime
  - details: string (optional JSON)
  - outcome: string (SUCCESS/FAILURE)
- **Relationships**:
  - Belongs to one User
  - References zero or one Memory
- **Traces to**:
  - S7: Audit logs capture memory operations
  - NFR12: Clear error messages and logging
  - NFR2: No leakage (audit can detect improper access)
  - All FRs: Enables traceability

---
*End of Data Model*