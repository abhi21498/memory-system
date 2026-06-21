# Dependency Graph

This document outlines the dependencies between implementation tasks. A task must be completed before any tasks that depend on it can begin. The graph is directed and acyclic.

## Task Dependencies

T01 (MemoryObject) -> T03, T04, T05, T06, T07, T08, T09, T10, T11, T18
T02 (In-memory store) -> T03, T04, T05, T06, T07, T08, T09, T10, T11
T03 (storeMemory) -> T08, T19
T04 (getMemory) -> T19
T05 (updateMemory) -> T13, T19
T06 (deleteMemory) -> T10, T19
T07 (queryMemories) -> T12, T19
T08 (addMemory) -> T19
T09 (getAllMemoriesForUser) -> T19
T10 (forgetMemory) -> T19
T11 (decayMemories) -> T16 (DECAY policy), T19
T12 (Retrieval Engine scoring) -> T19
T13 (Reflection Engine analyzeFeedback) -> T19
T14 (Reflection Engine updateModel) -> T19
T15 (Governance validateMemory) -> T03, T05, T06, T19
T16 (Governance applyPolicy) -> T11, T19
T17 (Governance auditLog) -> T03, T05, T06, T10, T13, T19
T18 (Context Composer) -> T19
T19 (demo.py update) -> (all prior tasks)
T20 (Verification) -> T19

## Sprint Allocation

### Sprint 0 (Foundation)
- T01: MemoryObject
- T02: In-memory store
- T03: storeMemory
- T04: getMemory
- T05: updateMemory
- T06: deleteMemory
- T07: queryMemories
- T08: addMemory
- T09: getAllMemoriesForUser
- T10: forgetMemory
- T11: decayMemories

### Sprint 1 (Core Functionality)
- T12: Retrieval Engine scoring
- T13: Reflection Engine analyzeFeedback
- T14: Reflection Engine updateModel
- T15: Governance validateMemory
- T16: Governance applyPolicy
- T17: Governance auditLog
- T18: Context Composer

### Sprint 2 (Integration & Demo)
- T19: Update demo.py and integrate all components
- T20: Verify demo and prepare for review

## Critical Path

The critical path for the demo (longest sequence of dependent tasks) is:
T01 → T02 → T03 → T05 → T13 → T15 → T16 → T17 → T18 → T19 → T20

Alternative paths (T04, T06, T07, T08, T09, T10, T11, T12, T14) are not on the critical path but are required for full functionality.

-- End of Dependency Graph --