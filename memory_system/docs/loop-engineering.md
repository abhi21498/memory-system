# Memory Loop Engineering Pipeline

This document describes the end-to-end engineering pipeline for the memory system, covering the stages: Capture → Extract → Evaluate → Store → Retrieve → Compose → Reflect → Decay. Each stage is defined by its inputs, outputs, success criteria, failure modes, and metrics. The description is intentionally abstract and free of implementation, code, storage, or infrastructure details.

---

## 1. Capture

**Inputs**  
- Raw conversational data (user utterances, system responses, contextual signals)  
- Session metadata (user ID, session ID, timestamps)  
- Current working memory state (if any)  

**Outputs**  
- A capture artifact containing the raw interaction data and associated metadata  

**Success Criteria**  
- All user and system utterances in the turn are recorded without loss  
- Metadata (user ID, session ID, timestamp) is correctly attached  

**Failure Modes**  
- Data loss: truncation or dropping of utterances  
- Metadata corruption: incorrect or missing user/session IDs  
- Timing errors: inaccurate timestamps  

**Metrics**  
- Capture completeness rate (% of turns fully captured)  
- Metadata accuracy rate (%)  
- Average capture latency (ms)  

---

## 2. Extract

**Inputs**  
- Capture artifact from the Capture stage  
- Memory taxonomy (definitions of memory types)  
- Current user profile (optional, for context-aware extraction)  

**Outputs**  
- One or more candidate memory items, each with:  
  - Extracted content (textual summary or fact)  
  - Preliminary memory type suggestion  
  - Provenance reference (pointer back to capture artifact)  

**Success Criteria**  
- Extracted content accurately represents the salient information from the turn  
- Preliminary type aligns with the memory taxonomy rules  
- Provenance correctly links to the source capture  

**Failure Modes**  
- Over-extraction: capturing irrelevant or noisy information  
- Under-extraction: missing important facts or preferences  
- Misclassification: assigning an incorrect memory type  
- Provenance errors: broken or incorrect links to source  

**Metrics**  
- Extraction precision (% of extracted items that are valid memories)  
- Extraction recall (% of true memories in the turn that are extracted)  
- Type classification accuracy (%)  
- Average extraction latency (ms)  

---

## 3. Evaluate

**Inputs**  
- Candidate memory items from Extract  
- User feedback signals (if available, e.g., explicit corrections, engagement)  
- Current memory store statistics (e.g., importance distribution)  
- Confidence models (for classification and importance)  

**Outputs**  
- Evaluated memory items with:  
  - Final memory type  
  - Importance score (0.0–1.0)  
  - Confidence score (0.0–1.0)  
  - Decision to store or discard (based on importance threshold)  

**Success Criteria**  
- Importance scores correctly predict future utility of the memory  
- Confidence scores reflect the reliability of type and importance assignments  
- Only memories with importance above the storage threshold are marked for storage  

**Failure Modes**  
- Importance miscalibration: high scores for low-value memories or vice versa  
- Overconfidence: high confidence in incorrect assessments  
- Threshold misapplication: storing too many or too few memories  

**Metrics**  
- Importance prediction accuracy (measured via later retrieval usefulness)  
- Confidence calibration (reliability diagram)  
- Storage precision (% of stored memories that are truly valuable)  
- Storage recall (% of valuable memories that are stored)  
- Average evaluation latency (ms)  

---

## 4. Store

**Inputs**  
- Evaluated memory items marked for storage  
- Current memory store state (for deduplication and conflict resolution)  
- User ID (to enforce isolation)  

**Outputs**  
- Confirmation of storage (memory ID) or rejection reason  
- Updated memory store (logically)  

**Success Criteria**  
- Each approved memory is stored with a unique ID and correct user association  
- Duplicate or conflicting memories are handled per policy (e.g., merge, overwrite, or reject)  
- Storage operation completes without errors  

**Failure Modes**  
- Storage failure: inability to write to storage (transient or permanent)  
- Cross-user leakage: storing memory under wrong user ID  
- Duplicate explosion: excessive duplicates due to failed deduplication  
- Corruption: stored data does not match input  

**Metrics**  
- Storage success rate (% of store attempts that succeed)  
- Duplicate handling accuracy (%)  
- Cross-user leakage incidents (count)  
- Average storage latency (ms)  
- Storage throughput (memories/sec)  

---

## 5. Retrieve

**Inputs**
- Retrieval query (derived from current conversation, task, or context)
- User ID (to scope search)
- Retrieval parameters (limit, diversity, etc.)

**Outputs**
- A set of retrieved memory items, each with:
  - Content
  - Memory type
  - Importance
  - Confidence
  - Provenance
  - (Optional) relevance score

**Success Criteria**
- Returned memories are relevant to the query
- Ranking score is computed as weight = importance × recency × reinforcement, where recency decays exponentially with time since last access and reinforcement reflects positive feedback.
- Ranking reflects a combination of importance and relevance
- No memories from other users are included
- Retrieved set size respects the limit

**Failure Modes**
- Irrelevant retrieval: returning memories unrelated to the query
- Missing relevant memories: failing to return pertinent stored memories
- Ranking errors: low-importance memories ranked higher than high-importance ones
- Cross-user leakage: including another user's memories

**Metrics**
- Retrieval precision (% of returned memories that are relevant)
- Retrieval recall (% of relevant memories in store that are returned)
- Mean reciprocal rank (MRR) or NDCG for ranking quality
- Ranking weight effectiveness (e.g., NDCG using weight as score)
- Cross-user leakage rate (%)
- Average retrieval latency (ms)
- Queries per second (QPS)

---

## 6. Compose

**Inputs**  
- Retrieved memory set from Retrieve  
- Current conversation context or prompt  
- Model context window limits (token budget)  
- Formatting rules (how memories should be presented to the model)  

**Outputs**  
- A composed context string (or structured object) ready for injection into the LLM prompt  

**Success Criteria**  
- The composed context fits within the model's token limits  
- Retrieved memories are represented clearly and faithfully  
- The composition respects any required formatting (e.g., bullet points, tags)  
- No extraneous or misleading information is added  

**Failure Modes**  
- Context overflow: exceeding token limits, requiring truncation that may lose information  
- Misrepresentation: altering memory content during composition  
- Poor formatting: producing output that the model cannot parse effectively  
- Irrelevant inclusion: adding memories that do not aid the current task  

**Metrics**  
- Context token utilization (% of available budget used)  
- Composition fidelity score (human or automated check of content preservation)  
- Truncation frequency (% of compositions requiring truncation)  
- Average composition latency (ms)  

---

## 7. Reflect

**Inputs**  
- The model's output (response) generated using the composed context  
- User feedback (explicit or implicit, e.g., corrections, ratings, continuation)  
- The retrieved memories that influenced the output  
- Optionally, internal model signals (e.g., attention weights over memory tokens)  

**Outputs**  
- Feedback signals for the memory system:  
  - Indications of which memories were useful or not  
  - Corrections to memory content, type, importance, or confidence  
  - Signals for reinforcing or weakening specific memories  

**Success Criteria**  
- Useful memories receive positive reinforcement (e.g., importance boost)  
- Misleading or incorrect memories are penalized (e.g., importance reduction)  
- User corrections are accurately translated into memory updates  

**Failure Modes**  
- Misattribution: reinforcing the wrong memory based on noisy feedback  
- Over-reinforcement: causing importance saturation or instability  
- Failure to propagate user corrections to the store  
- Ignoring useful feedback signals  

**Metrics**  
- Feedback utilization rate (% of feedback that results in memory updates)  
- Reinforcement accuracy (% of updates that improve future prediction)  
- Correction latency (time from feedback to memory update)  
- Impact on retrieval precision/recall over time  

---

## 8. Decay

**Inputs**  
- Current memory store (all memories with metadata: importance, last accessed, access count, etc.)  
- Decay policies (rate, thresholds, time windows)  
- Optional: usage statistics from Retrieve and Reflect  

**Outputs**  
- Updated memory store with adjusted importance scores  
- Flags for memories that have fallen below forgetting thresholds (candidate for removal)  

**Success Criteria**  
- Importance of infrequently accessed, low-value memories decreases over time  
- High-importance, frequently accessed memories resist decay  
- Memories that reach forgetting thresholds are marked for purging (or actually purged, depending on policy)  
- No accidental boosting of irrelevant memories  

**Failure Modes**  
- Excessive decay: useful memories weakened too quickly  
- Insufficient decay: store grows with stale, low-value memories (pollution)  
- Incorrect application: boosting instead of weakening, or vice versa  
- Thrashing: memories oscillating near thresholds causing frequent store churn  

**Metrics**  
- Average importance decay rate for dormant memories (per day)  
- Percentage of store marked for forgetting per decay cycle  
- Store size growth rate (after decay)  
- Impact on retrieval precision (pre- vs post-decay)  
- Average decay latency (ms)  

---

## Pipeline Notes

- The pipeline operates continuously as part of the conversational turn loop.  
- Stages may overlap or be pipelined for efficiency (e.g., extraction of turn N while capture of turn N+1 occurs).  
- Feedback from Reflect and Decay can influence earlier stages (e.g., adjusting extraction heuristics or importance models).  
- All stages must respect user isolation (userId) and the core principle: store only information that improves future behavior.  
- Metrics should be collected and monitored to ensure the system meets its non-functional requirements (latency, privacy, etc.).  

---
*End of Memory Loop Engineering Pipeline Document*