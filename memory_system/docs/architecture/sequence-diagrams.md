# Sequence Diagrams

This document describes key interaction sequences in the memory system using textual descriptions of sequence diagrams. Each diagram traces to specific requirements.

## 1. Memory Storage Flow (Turn-based)

**Description**: Shows how a user utterance is captured, processed, and stored as a memory.

**Sequence**:
1. User → Context Layer: Utterance (raw text)
2. Context Layer → Memory Layer: Capture artifact (utterance + metadata)
3. Memory Layer → Memory Layer: Extract (classify type, propose content)
4. Memory Layer → Memory Layer: Evaluate (score importance, confidence, decide store)
5. Memory Layer → Governance Layer: Validate (check policies, provenance, sensitivity)
6. Governance Layer → Memory Layer: Approval/Rejection
7. Memory Layer → Memory Layer: Store (assign ID, persist)
8. Memory Layer → Context Layer: Storage confirmation (memory ID or rejection reason)

**Traces to**:
- FR1: Capture meaningful memories
- FR2: Classify memories
- FR3: Decide worth storing (importance)
- FR4: Persist memories safely
- FR9: Provide provenance
- NFR3: Memory survives restarts
- NFR4: Users can inspect/delete (implied via store confirmation)
- I1-I10: Invariants enforced during store (importance range, userId match, etc.)

## 2. Memory Retrieval and Context Composition Flow

**Description**: Shows how the system retrieves memories for a user query and composes context for the LLM.

**Sequence**:
1. User → Context Layer: Query or conversational turn needing context
2. Context Layer → Retrieval Layer: Retrieval query (text + userId + parameters)
3. Retrieval Layer → Memory Layer: Fan-out requests (vector, keyword, graph) [all scoped by userId]
4. Memory Layer → Retrieval Layer: Return raw candidate sets from each sub-system
5. Retrieval Layer → Retrieval Layer: Merge and rank (weight = importance × recency × reinforcement)
6. Retrieval Layer → Context Layer: Top-k ranked memories
7. Context Layer → Context Layer: Compose context (format, truncate to token limit)
8. Context Layer → LLM: Prompt with composed context
9. LLM → Context Layer: Generated response
10. Context Layer → User: Response

**Traces to**:
- FR5: Retrieve only relevant memories
- FR6: Compose retrieved memories into model context
- NFR1: Retrieval latency <100ms (covers steps 2-7)
- NFR2: No cross-user memory leakage (userId scoping in step 3)
- FR7: Support forgetting and decay (decay affects importance → weight)
- FR10: Improve through feedback (later, via reflection)
- I2: Disjoint user sets (enforced by userId scoping)
- I9: No memories from another user in retrieval results

## 3. Reflection and Memory Update Flow

**Description**: Shows how user feedback or LLM output triggers memory updates via the Reflection Layer.

**Sequence**:
1. User → Context Layer: Feedback (explicit correction, rating, or continuation)
2. Context Layer → Reflection Layer: Feedback + retrieved memories used + LLM output
3. Reflection Layer → Reflection Layer: Determine usefulness of each memory
4. Reflection Layer → Memory Layer: Update requests (adjust importance, confidence, content, type)
5. Memory Layer → Governance Layer: Validate update (schema, policy)
6. Governance Layer → Memory Layer: Approval/Rejection
7. Memory Layer → Memory Layer: Apply update (modify memory object)
8. Memory Layer → Context Layer: Update acknowledgment

**Traces to**:
- FR10: Continuously improve through feedback and reflection
- FR7: Support forgetting and memory decay (importance adjustments)
- FR3: Decide whether information is worth storing (updates change importance)
- FR9: Provide provenance and explainability (updates retain provenance)
- NFR5: Improved answer quality (feedback loop)
- MQ9: Memory updates applied correctly
- I6: Only store memories with positive importance (updates preserve this)
- I8: access_count non-negative (if updated)

## 4. Decay and Forgetting Flow

**Description**: Shows periodic decay and explicit forgetting operations.

**Sequence (Decay Cycle)**:
1. Scheduler → Governance Layer: Trigger decay cycle
2. Governance Layer → Memory Layer: Scan memories (user-scoped, importance, last access)
3. Memory Layer → Governance Layer: Return candidate memories with decay factors
4. Governance Layer → Memory Layer: Apply decay (adjust importance, mark for forgetting if below threshold)
5. Memory Layer → Memory Layer: Persist updated importance
6. Memory Layer → Context Layer: Decay completion signal (optional)

**Sequence (Explicit Forgetting)**:
1. User → Context Layer: Forget request (memory ID or query)
2. Context Layer → Memory Layer: Forget request (with userId)
3. Memory Layer → Governance Layer: Validate request (ownership, policy)
4. Governance Layer → Memory Layer: Approval
5. Memory Layer → Memory Layer: Delete memory (or mark as forgotten)
6. Memory Layer → Context Layer: Forget confirmation

**Traces to**:
- FR7: Support forgetting and memory decay
- FR3: Decide worth storing (decay reduces importance, may lead to forgetting)
- NFR2: No cross-user leakage (user-scoped operations)
- NFR4: Users can delete memories
- S2: Right to be forgotten
- S9: Secure erasure of forgotten memories
- I4: System never stores a forgotten memory (explicit removal)
- I1-I10: Invariants maintained (e.g., importance stays in [0,1] after decay)

## 5. Governance and Safety Checks Flow

**Description**: Shows how governance policies are applied across layers (example: storage).

**Sequence** (applies to storage flow step 5 above):
1. Memory Layer → Governance Layer: Memory object for validation
2. Governance Layer → Governance Layer: Check schema (I8), userId match (I2), provenance non-empty (I3), importance range (I1)
3. Governance Layer → Governance Layer: Scan for sensitive data (PII, secrets) per policy
4. Governance Layer → Governance Layer: Apply data minimization (reject if importance too low)
5. Governance Layer → Memory Layer: Approval with possible sanitization or rejection reason

**Traces to**:
- NFR2: No cross-user leakage (userId check)
- NFR3: Memory survives restarts (implies valid storage)
- NFR4: Users can inspect/delete (governance enables controls)
- NFR5-12: Various NFRs (privacy, compliance, security)
- S1-S10: Safety tests (injection, DoS, audit, etc.)
- I1-I10: All invariants validated

---
*End of Sequence Diagrams*