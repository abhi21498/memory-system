# Demo Boundary

This document outlines what will be demonstrated when running the updated `demo.py` at the end of the 3‑hour implementation window. The demo respects the existing architecture and the implementation boundary; it does not introduce new requirements or redesign the system.

## Demo Scenario

The demo simulates a user interacting with an AI assistant over three conversations, showcasing the core memory loop:

1. **Conversation 1 – Memory Capture**  
   - User shares a preference, a long‑term goal, and an active project.  
   - Each statement is captured as a memory object (type, content, importance, source).  
   - The system stores the memories in the in‑memory Memory System, enforcing userId scoping and basic validation.

2. **Conversation 2 – Retrieval & Composition**  
   - User asks for help drafting an email about the memory‑system project.  
   - The Retrieval Engine receives the query, scores stored memories by importance × recency × accessCount, and returns the top‑k.  
   - The Context Composer formats the retrieved memories into a concise context string (bullet list, token‑limited).  
   - The demo prints the retrieved memories and the composed context, illustrating how the AI would use this information.

3. **Conversation 3 – Feedback & Reflection**  
   - User provides corrective feedback (“I now prefer a more casual tone”).  
   - The Reflection Engine analyzes the feedback, generates an importance boost for the related preference memory, and updates the memory object.  
   - The demo shows the updated importance and confidence values.

4. **Forgetting Demonstration**  
   - User requests forgetting of the initial formal‑preference memory.  
   - The Governance Layer validates the request, the Memory System removes the memory, and the audit log records the deletion.  
   - The demo confirms the memory is no longer retrievable.

5. **Memory Decay Demonstration**  
   - Simulated passage of time triggers the decay policy.  
   - Low‑access, older memories have their importance reduced according to the decay rate; frequently accessed memories remain stable.  
   - The demo lists memories before and after decay, showing the effect.

## What Is Shown (Real Implementation)

- **Memory System**: Create, read, update, delete, query, decay, forget operations.
- **Retrieval Engine**: Keyword‑based scoring and ranking.
- **Reflection Engine**: Importance adjustment based on feedback.
- **Governance Layer**: Validation (importance range, source non‑empty, userId ownership) and audit logging.
- **Context Composer**: Bullet‑list formatting with simple token‑limit trimming.
- **Chat Interface**: Console‑based simulation of the three conversations (no GUI).

## What Is Mocked / Stubs (Not Implemented)

- **Vector Database & Graph Subsystems**: The Retrieval Engine skips vector and graph paths; only keyword search is functional. A comment in the code indicates where these would plug in.
- **Analytics**: Simple in‑memory counters (e.g., number of stores, retrievals) are printed at the end; no persistent analytics pipeline.
- **Orchestrator & Planner Agent**: No code is added; their responsibilities are implicitly fulfilled by the sequential demo steps.
- **External Persistence**: The store is purely in‑memory (resets on demo restart); no file or database is used.

## Expected Output

When the demo runs, the user will see console output similar to:

```
=== ChatGPT-Style Memory System Demo ===

--- Conversation 1 ---
Stored preference memory (ID: a1b2c3d4...)
Stored goal memory (ID: e5f6g7h8...)
Stored project memory (ID: i9j0k1l2...)

--- Conversation 2 (Later) ---
User: Can you help me draft an email to my manager about the memory system project?
Retrieved 3 relevant memories:
  1. [active_project] User is currently working on a memory system project for office work (importance: 0.70)
  2. [long_term_goal] User's long-term goal is to become a senior software engineer at a product-based company (importance: 0.90)
  3. [user_preference] User prefers to communicate in a formal tone. (importance: 0.80)
Context for AI model:
- [active_project] User is currently working on a memory system project for office work (source: convo_001)
- [long_term_goal] User's long-term goal is to become a senior software engineer at a product-based company (source: convo_001)
- [user_preference] User prefers to communicate in a formal tone. (source: convo_001)

--- Conversation 3 (Next Day) ---
User: Actually, I've decided I prefer a more casual tone in team communications.
Stored updated preference memory (ID: m3n4o5p6...)

--- All Memories for User ---
[active_project] User is currently working on a memory system project for office work
  Importance: 0.70, Created: ...
  Accessed: 1 times, Last accessed: ...
[long_term_goal] User's long-term goal is to become a senior software engineer at a product-based company
  Importance: 0.90, Created: ...
  Accessed: 0 times, Last accessed: ...
[user_preference] User now prefers a more casual tone in team communications, though still formal with management.
  Importance: 0.80, Created: ...
  Accessed: 0 times, Last accessed: ...

--- Demonstrating Forgetting ---
User wants to forget the initial formal preference memory (ID: a1b2c3d4...)
Memory forgotten.
Memories after forgetting:
Total memories: 3
  [active_project] ...
  [long_term_goal] ...
  [user_preference] (updated preference) ...

--- Demonstrating Memory Decay ---
Applying memory decay (simulating 60 days passage, low access memories decay faster)...
Memories after decay:
  [active_project] User is currently working on a memory system project for office work (importance: 0.66)
  [long_term_goal] User's long-term goal is to become a senior software engineer at a product-based company (importance: 0.86)
  [user_preference] User now prefers a more casual tone in team communications, though still formal with management. (importance: 0.76)

=== Demo Complete ===
```

The exact IDs and timestamps will vary, but the flow and the effects of storage, retrieval, feedback, forgetting, and decay will be visible.

## Safety & Isolation

- All operations are scoped to the demo `userId`; no cross‑user data is present.
- Validation prevents storing memories with empty source or out‑of‑range importance.
- The audit log captures each store, update, delete, and decay action.

## Run Instructions

From the repository root:

```bash
cd memory_system
python memory_system/demo.py
```

(The demo will use the in‑memory implementations; no external dependencies are required.)

-- End of Demo Boundary --