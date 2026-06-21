# Capability Matrix

This matrix classifies each architectural component according to what will be realized in the next 3 hours of work. Classifications are:

- **Fully Implemented Candidate**: Component will be implemented with functional code that satisfies its defined responsibilities.
- **Mocked for Demo**: Component will be simulated or stubbed to allow demonstration of dependent functionality; no real implementation.
- **UI Visible Only**: Component pertains to user interface; only a minimal console/demo representation will be shown.
- **Future Phase**: Component is deferred to later work; no effort will be expended in this iteration.

| Component | Description (from Architecture) | Classification | Notes |
|-----------|---------------------------------|----------------|-------|
| Chat Interface | Handles user interaction (input/output) and conversational flow. | UI Visible Only | A simple console-based demo will illustrate interaction; no GUI or web interface will be built. |
| Orchestrator | Coordinates workflow between modules (e.g., triggering memory capture, retrieval, reflection). | Future Phase | Defined in Hermes Agent framework; out of scope for this memory-system iteration. |
| Planner Agent | Determines steps or goals based on user intent and memory context. | Future Phase | Not part of the memory system design; deferred. |
| Memory System | Stores and manages long-term memories; enforces per‑user isolation, importance, confidence, provenance. | Fully Implemented Candidate | In‑memory store with CRUD operations, userId scoping, and basic validation. |
| Retrieval Engine | Executes retrieval strategies (vector, keyword, graph) and ranks results by importance × recency × reinforcement. | Fully Implemented Candidate | Simple keyword‑based retrieval with importance weighting; vector and graph subsystems mocked. |
| Reflection Engine | Analyzes LLM output and user feedback to generate reinforcement signals and update memory objects. | Fully Implemented Candidate | Basic importance adjustment based on feedback; no model retraining. |
| Vector Database | Provides similarity search for semantic retrieval. | Mocked for Demo | Not implemented; retrieval falls back to keyword search. |
| Analytics | Collects usage and performance metrics (latency, hit rates, etc.). | Mocked for Demo | Simple in‑memory counters exposed in demo; no persistent analytics pipeline. |
| Governance | Enforces policies: data minimization, access control, audit logging, consent, right‑to‑be‑forgotten. | Fully Implemented Candidate | Validation of memory objects, userId checks, and in‑memory audit log. |
| Context Composer | Formats retrieved memories into LLM‑usable context (bullet/paragraph, token‑limited). | Fully Implemented Candidate | Straight‑forward formatting function with token‑limit trimming. |

-- End of Capability Matrix --