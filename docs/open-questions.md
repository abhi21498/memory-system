# Open Questions

This document lists questions that arose during the Design Readiness Review and require clarification or decision before proceeding to detailed implementation. Answering these will help close gaps and mitigate risks identified in the readiness review and risk register.

## Requirements & Scope
1. **Memory Export/Portability**: Should the system provide an explicit export function for users to download their memories (e.g., for GDPR compliance or backup)? If so, what format, frequency, and security controls should apply?
2. **User Memory Editing**: Should users be allowed to directly edit or correct stored memories (beyond providing feedback that the system may act on)? If yes, what validation and authorization rules apply?
3. **Memory Versioning/History**: Is it required to maintain a revision history of memories (e.g., for auditing, rollback, or compliance)? If yes, how should versions be stored and accessed?

## Architecture & Design
4. **Embedding Generation**: Where should embedding vectors be generated (e.g., dedicated Embedding Layer, within Memory Layer, or Retrieval Layer)? What model(s) should be used, and how should they be versioned and served?
5. **Model Storage & Management**: How should the classification and importance models updated by the Reflection Layer be stored, versioned, and served? What is the process for model promotion and rollback?
6. **Policy Definition & Administration**: How are governance policies (e.g., decay rates, importance thresholds, data minimization rules) defined, updated, and administered? Is there a policy store or configuration service?
7. **Memory Update Authorization**: Under what conditions can memories be updated (e.g., only via reflection, via user request, via system processes)? What authorization checks are required?
8. **Caching Strategy**: Should an explicit caching layer be introduced for frequently accessed memories to meet latency targets? If yes, what caching algorithm, size, and invalidation policy should be used?
9. **Handling of Similar Memories**: Should the system automatically merge or link highly similar memories (beyond the optional MemoryLink) to reduce redundancy? If yes, what similarity threshold and merging strategy should be used?

## Data & Storage
10. **Schema Versioning**: What is the strategy for evolving the memory object schema (e.g., adding fields, changing types)? How will backward and forward compatibility be ensured?
11. **Model Drift Management**: How should changes to embedding or classification models be handled with respect to existing stored memories (e.g., re-scoring, re-indexing)? What is the schedule and process?
12. **Policy Retroactivity**: When governance policies (e.g., decay rate, importance threshold) are updated, should they be applied retroactively to existing memories? If yes, what is the backfill process and performance impact?
13. **Storage Abstraction**: Should the storage layer be abstracted to allow swapping implementations (e.g., different vector stores, databases) without impacting upper layers? If yes, what interface should be defined?
14. **Secure Erasure Guarantees**: What level of secure erasure is required for forgotten memories (e.g., logical deletion, cryptographic erasure, physical destruction)? How will compliance be verified?

## Observability & Monitoring
15. **Distributed Tracing**: Should trace IDs be propagated across all layers to enable end-to-end tracing of memory operations? If yes, what tracing standard (e.g., OpenTelemetry) should be used?
16. **Alerting Thresholds**: What are the target thresholds for key metrics (retrieval latency, error rates, store growth, importance distribution) that should trigger alerts?
17. **Privacy-Safe Logging**: What contextual information (e.g., query text, userId) can be safely logged for debugging without violating privacy? What sanitization or masking should be applied?
18. **Health Dashboards**: What key performance and health indicators should be visualized in operational dashboards (e.g., retrieval precision, memory store size, latency histograms)?

## Security & Privacy
19. **Injection Defense**: Beyond treating memory content as plain text, are additional defenses needed against potential injection if memory usage evolves (e.g., if memories are ever used in code generation)?
20. **Side-Channel Mitigation**: What specific measures should be taken to minimize timing or cache-based side channels in memory retrieval (e.g., constant-time algorithms, noise injection)?
21. **Sensitive Data Detection**: Should the system automatically detect and flag potential sensitive information (e.g., passwords, SSNs) in memories and prompt user consent before storage?
22. **Audit Log Sanitization**: What specific sanitization rules should be applied to audit logs to prevent leakage of sensitive information (e.g., hashing memory IDs, redacting content)?
23. **Access Control Review**: How frequently should governance and memory access policies be reviewed and tested for correctness?

## Operations & Migration
24. **Disaster Recovery**: What are the recovery time objectives (RTO) and recovery point objectives (RPO) for the memory store? What backup and restore procedures should be in place?
25. **Rolling Updates**: How should system updates (e.g., model changes, policy updates) be rolled out to minimize downtime and risk of inconsistency?
26. **Backward Compatibility**: How long should older versions of APIs or schemas be supported to allow clients to migrate gracefully?
27. **Resource Planning**: What are the estimated resource requirements (CPU, memory, storage, network) per user and at scale (thousands of concurrent users) to meet latency and throughput goals?

## Implementation & Testing
28. **Test Data Generation**: How should realistic test data (memories, queries, user interactions) be generated for performance and validation testing?
29. **Failure Injection**: What failure modes should be regularly tested via chaos engineering (e.g., store latency, embedding outage, network partition)?
30. **User Studies**: What user studies or experiments should be conducted to validate assumptions about importance scoring, confidence calibration, and reflection effectiveness?

---
*End of Open Questions Document*