# Requirements Traceability Matrix

This matrix maps each functional requirement (FR) to its corresponding architecture components, APIs, database entities, test cases, implementation owner, and verification method. No new requirements are introduced, and the existing design is not altered.

| FR ID | Description | Architecture Component(s) | API(s) | Database Entity(ies) | Test Case ID(s) | Implementation Owner | Verification Method |
|-------|-------------|---------------------------|--------|----------------------|-----------------|----------------------|---------------------|
| FR1 | The system shall capture meaningful memories from conversations. | Context Layer | captureTurn (Context Layer API) | Memory, User | A1, A2, A3, A4 | Backend Engineer | Inspection of memory logs; verification that memories are stored after user interactions. |
| FR2 | The system shall classify memories into appropriate memory types (e.g., user_preference, long_term_goal, active_project, communication_style, learned_fact, general). | Memory Layer | storeMemory, updateMemory | Memory (type attribute) | MQ1 | ML Engineer | Unit tests for classification algorithm; review of classified memories in storage. |
| FR3 | The system shall decide whether information is worth storing based on importance scoring. | Memory Layer, Governance Layer, Reflection Layer | storeMemory, updateMemory, applyPolicy (DECAY, DATA_MINIMIZATION), analyzeFeedback (importanceDelta) | Memory (importance attribute) | MQ2, MQ5, MQ9 | Data Scientist | Validation of importance scoring logic; testing with low/high value inputs. |
| FR4 | The system shall persist memories safely to survive system restarts. | Memory Layer, Governance Layer | storeMemory, getMemory, updateMemory, deleteMemory | Memory (all attributes) | A5, R6 | Backend Engineer | Restart the system and verify memories are still present. |
| FR5 | The system shall retrieve only relevant memories for a given query or context. | Retrieval Layer, Memory Layer, Context Layer | queryMemories, retrieve, getMemory | Memory | R1, R2, R3, R4, R5, R6, R7, A1, A2, A3, A4 | Backend Engineer | Precision and recall tests on memory retrieval; latency measurements. |
| FR6 | The system shall compose retrieved memories into model context in a format usable by the LLM. | Context Layer, Retrieval Layer | composeContext | Memory | A1, A2, A3, A4 | Backend Engineer | Integration test with LLM; check that context is correctly formed and used. |
| FR7 | The system shall support forgetting and memory decay to remove outdated or low-importance memories. | Governance Layer, Memory Layer, Reflection Layer | deleteMemory, applyPolicy (DECAY, DATA_MINIMIZATION), analyzeFeedback (importanceDelta) | Memory (importance, accessCount, lastAccessed) | MQ5, MQ6, MQ7, S2, R5 | Backend Engineer | Verify that memories are faded or removed based on decay policies; check importance scores over time. |
| FR8 | The system shall prevent cross-user memory leakage by isolating memories per user. | All Layers (enforced via userId scoping) | All APIs (require userId parameter) | User, Memory | S1, S4, S7, R4, A5 | Security Engineer | Security testing: attempt to access one user's memories as another user; verify isolation. |
| FR9 | The system shall provide provenance and explainability for each memory (source, timestamp, confidence). | Memory Layer, Context Layer, Reflection Layer | storeMemory, updateMemory, getMemory, queryMemories, retrieve | Memory (source, createdAt, updatedAt, confidence) | MQ4, MQ3, MQ9, R7, MQ10 | Backend Engineer | Audit trail verification; check that each memory record includes provenance metadata. |
| FR10| The system shall continuously improve through feedback and reflection (e.g., user corrections, usage patterns). | Reflection Layer, Memory Layer, Governance Layer, Context Layer | provideFeedback, analyzeFeedback, updateModel, updateMemory, applyPolicy | Memory (importance, confidence), AuditLog | MQ9, MQ10, S8, A2 | ML Engineer | A/B testing with feedback loops; measure improvement in memory precision/recall over time. |

## Orphaned Components
None. All architecture components (Context Layer, Memory Layer, Retrieval Layer, Governance Layer, Reflection Layer) are mapped to at least one functional requirement.

## Orphaned Requirements
None. All functional requirements (FR1-FR10) are mapped to at least one architecture component, API, database entity, and test case.

-- End of Traceability Matrix --