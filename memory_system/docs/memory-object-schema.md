# Memory Object Schema

This document defines the schema for a memory object in the ChatGPT-style memory system. The schema is based on the approved requirements and memory taxonomy, and is designed to be storage-agnostic.

## Memory Object Fields

| Field | Type | Description | Constraints | Rationale |
|-------|------|-------------|-------------|-----------|
| id | string | Unique identifier for the memory | UUID or ULID format; globally unique | Enables precise referencing, updating, and deletion of memories; prevents collisions. |
| userId | string | Identifier of the user to whom this memory belongs | Non-empty string; must match authenticated user | Prevents cross-user memory leakage; ensures memory isolation per user. |
| type | string | Categorization of the memory | Must be one of: `user_preference`, `long_term_goal`, `active_project`, `communication_style`, `learned_fact`, `project_knowledge`, `general` | Enables organized storage, retrieval, and application of different retention/retrieval strategies per memory type. |
| content | string | The actual information stored in the memory | Non-empty string; reasonable length limits (to be defined in implementation) | Contains the meaningful information extracted from conversations that improves future behavior. |
| importance | float | Score indicating the memory's value for future behavior | Range [0.0, 1.0]; higher = more important | Embodies the core principle: store only information that improves future behavior. Used for retention decisions and retrieval ranking. |
| confidence | float | Score indicating confidence in the memory's classification and importance | Range [0.0, 1.0]; higher = more confident | Supports explainability and provenance; allows the system to weigh memories by reliability; reflects uncertainty in automated classification/scoring. |
| source | string | Provenance information indicating where the memory originated | Non-empty string; e.g., conversation ID, timestamp, or summary of source context | Provides traceability and explainability; enables users to understand why a memory was stored; supports auditing and debugging. |
| createdAt | datetime | Timestamp when the memory was initially created and stored | ISO 8601 format; must be a valid past timestamp | Enables tracking of memory age for decay policies; supports temporal querying and analytics. |
| updatedAt | datetime | Timestamp when the memory was last modified (content, importance, confidence, etc.) | ISO 8601 format; must be >= createdAt | Tracks when the memory was last revised; important for detecting stale memories and triggering re-evaluation. |

## Schema Notes

1. **Immutability of Core Identity**: The `id` and `userId` fields are immutable after creation. To change the user association, a new memory must be created and the old one forgotten.

2. **Type Enforcement**: The `type` field must conform to the predefined memory types defined in the memory taxonomy. Extension of types requires schema versioning.

3. **Score Semantics**: 
   - `importance` reflects the predicted utility of the memory for improving future behavior.
   - `confidence` reflects the system's certainty in the correctness of the `type` and `importance` assignments.
   - Both scores are independent; a memory can be high importance but low confidence (e.g., inferred from ambiguous context) or vice versa.

4. **Provenance**: The `source` field should contain sufficient information to trace the memory back to its originating conversation or interaction, without necessarily storing the full conversation (to balance explainability with storage efficiency).

5. **Time Handling**: All timestamps should be stored in UTC and formatted according to ISO 8601 (e.g., "2026-06-21T10:30:00Z"). The system should use monotonic clocks where possible to avoid issues with system time changes.

6. **Extension**: Future versions of the schema may add fields (e.g., for encryption flags, version numbers, or additional metadata) but must not change the semantics of existing fields without a major version bump.

## Relationship to Memory Lifecycle

This schema represents a memory object at rest in storage. The memory's lifecycle state (e.g., ENCODED, CONSOLIDATING, ACTIVE, DORMANT, FADED, FORGOTTEN) is not stored as a field but can be derived from:
- Current time vs. `createdAt` and `updatedAt`
- `importance` score
- Access frequency (which would be tracked separately in the memory system's operational state)

## Validation Rules

Any memory object must satisfy the following constraints to be considered valid:

1. `id` is a non-empty string in UUID or ULID format.
2. `userId` is a non-empty string.
3. `type` is exactly one of the predefined memory types.
4. `content` is a non-empty string.
5. `importance` is a float between 0.0 and 1.0 inclusive.
6. `confidence` is a float between 0.0 and 1.0 inclusive.
7. `source` is a non-empty string.
8. `createdAt` and `updatedAt` are valid ISO 8601 timestamps.
9. `updatedAt` >= `createdAt`.

## Example Memory Object

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "userId": "user_abhijeet_123",
  "type": "long_term_goal",
  "content": "User's long-term goal is to become a senior software engineer at a product-based company.",
  "importance": 0.9,
  "confidence": 0.85,
  "source": "convo_001: User discussed career aspirations during onboarding",
  "createdAt": "2026-06-20T14:30:00Z",
  "updatedAt": "2026-06-20T14:30:00Z"
}
```

---
*End of Memory Object Schema Document*