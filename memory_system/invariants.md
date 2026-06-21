# Invariants Specification

| ID | Description | Rationale |
|----|-------------|-----------|
| I1 | For every memory, the importance score shall be in the range [0.0, 1.0]. | Ensures consistency in importance scoring and prevents invalid values. |
| I2 | For any two distinct users, the sets of memory IDs shall be disjoint (no overlapping memories). | Guarantees prevention of cross-user memory leakage. |
| I3 | Every stored memory shall have non-empty provenance (e.g., conversation ID, timestamp). | Ensures traceability and explainability of memories. |
| I4 | The system shall never store a memory that has been explicitly forgotten by the user (if a forgetting mechanism exists). | Respects user intent to remove data. |
| I5 | Every memory shall have a memory type from the predefined set (user_preference, long_term_goal, active_project, communication_style, learned_fact, project_knowledge, general). | Ensures consistency in classification. |
| I6 | The system shall only store memories that have been evaluated to have positive importance (i.e., importance > 0) unless temporarily held for scoring. | Embodies the core principle: store only information that improves future behavior. |
| I7 | For any memory, the accessed_at timestamp shall be greater than or equal to the created_at timestamp. | Ensures logical consistency of access times. |
| I8 | The access_count for a memory shall never be negative and shall increment only on retrieval. | Ensures correct tracking of memory usage. |
| I9 | The system shall never return memories from another user in response to a retrieval query. | Stronger form of I2; ensures query isolation. |
| I10| The system shall always compose context in a format that is parsable by the target LLM (e.g., plain text, structured as required). | Ensures compatibility with the language model. |