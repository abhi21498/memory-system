# Memory Taxonomy

## Memory Types

1. **Working Memory**
   - **Purpose**: Holds immediate context for the current turn of conversation, including recent utterances, active goals, and temporary bindings.
   - **Retention Strategy**: Volatile; lasts only for the duration of the current conversational turn or until explicitly cleared. Information decays rapidly if not rehearsed or promoted.
   - **Retrieval Strategy**: Direct access via focus of attention; no search required. Retrieval is immediate and accurate for the current focus.
   - **Failure Modes**: 
     - *Overflow*: Too many items causing loss of older items.
     - *Distraction*: Irrelevant intrusions displacing task-relevant information.
     - *Decay*: Loss of information due to time or interference.

2. **Session Memory**
   - **Purpose**: Retains information relevant to the current conversation session (across multiple turns) to maintain coherence, track evolving user intent, and avoid repetition within the session.
   - **Retention Strategy**: Persists for the duration of the session (typically until the user ends the conversation or after a timeout). May be summarized or compressed to fit within limits.
   - **Retrieval Strategy**: Content-based or recency-based retrieval; uses keywords, entities, or temporal cues to fetch relevant parts of the session history.
   - **Failure Modes**:
     - *Staleness*: Holding outdated information that no longer reflects the current context.
     - *Overload*: Session history too long, leading to retrieval inefficiency or missing critical details.
     - *Confusion*: Mixing up intents or entities from different parts of the session.

3. **Long-Term Memory (LTM)**
   - **Purpose**: Stores enduring user-specific knowledge such as preferences, goals, communication style, and learned facts that improve future behavior across sessions.
   - **Retention Strategy**: Semi-permanent; retained until explicitly forgotten, decayed due to disuse, or superseded by new information. Importance scores determine longevity.
   - **Retrieval Strategy**: Associative retrieval based on relevance to the current query or context. Uses similarity matching (e.g., vector embeddings) and importance weighting.
   - **Failure Modes**:
     - *Forgetting*: Loss of useful information due to decay or interference.
     - *Misattribution*: Retrieving a memory that is not actually relevant (false positive).
     - *Blocking*: Inability to retrieve a memory that is stored but not accessible due to cues.

4. **Knowledge Memory**
   - **Purpose**: Holds general world knowledge, domain-specific information, and procedural knowledge that is not user-specific but aids in reasoning and task completion.
   - **Retention Strategy**: Semi-static; updated infrequently via system updates, fine-tuning, or curated knowledge injection. Not subject to per-user forgetting.
   - **Retrieval Strategy**: Retrieval augmented generation (RAG) or direct access via internal knowledge bases; triggered by task requirements or query analysis.
   - **Failure Modes**:
     - *Staleness*: Knowledge becomes outdated.
     - *Inaccuracy*: Storing incorrect or biased information.
     - *Irrelevance*: Retrieving knowledge that is not pertinent to the current task.

## Memory Lifecycle

The memory lifecycle describes how a memory progresses from creation to potential forgetting:

1. **Encoding**: Information is perceived and transformed into a memory representation. This involves classification, importance scoring, and initial storage.
2. **Storage**: The memory is placed in the appropriate memory system (Working, Session, LTM, or Knowledge) based on its type and expected utility.
3. **Consolidation**: For memories intended for long-term retention, a process stabilizes the memory trace, making it resistant to interference. This may involve rehearsal, sleep-like processes (in biological analogues), or strengthening associations.
4. **Retrieval**: When needed, the memory is accessed based on cues. Successful retrieval can strengthen the memory (reconsolidation).
5. **Forgetting/Decay**: Memories that are not retrieved or deemed low in importance may fade over time or be actively removed to prevent interference and pollution.

## Memory State Machine

Each memory instance can be in one of the following states:

- **ENCODED**: Just created, initial importance assigned, stored in initial buffer (e.g., working memory).
- **CONSOLIDATING**: Being processed for long-term retention (e.g., being transferred to LTM).
- **ACTIVE**: Successfully retrieved and currently in use; importance may be boosted.
- **DORMANT**: Stored but not recently accessed; subject to decay based on disuse.
- **FADED**: Importance has fallen below a threshold; candidate for forgetting.
- **FORGOTTEN**: Explicitly removed or decayed to the point of being purged from storage.

Transitions:
- ENCODED -> CONSOLIDATING (if importance > threshold and not working memory)
- ENCODED -> ACTIVE (if immediately retrieved)
- CONSOLIDATING -> ACTIVE (upon retrieval during consolidation)
- CONSOLIDATING -> DORMANT (if consolidation completes without retrieval)
- ACTIVE -> DORMANT (after use, if not immediately re-retrieved)
- DORMANT -> ACTIVE (upon retrieval)
- DORMANT -> FADED (if importance decays below threshold due to disuse)
- FADED -> FORGOTTEN (if not re-consolidated or retrieved within a grace period)
- Any state -> FORGOTTEN (via explicit user forgetting or system-initiated privacy compliance)

## Memory Classification Rules

Memories are classified into types based on content and context. The following rules are applied during encoding:

1. **User Preference**: 
   - Keywords: prefer, like, dislike, favorite, always, never, tend to, usually.
   - Context: Statements about personal habits, choices, or inclinations.
   - Example: "I prefer to communicate in a formal tone."

2. **Long-Term Goal**: 
   - Keywords: goal, objective, target, aim, aspire, plan to, hope to, want to be.
   - Context: Statements about future achievements, career ambitions, or personal milestones.
   - Example: "My long-term goal is to become a senior software engineer."

3. **Active Project**: 
   - Keywords: project, task, assignment, deadline, working on, currently, in progress.
   - Context: Statements about ongoing work, specific deliverables, or time-bound activities.
   - Example: "I'm currently working on a memory system project for my office work."

4. **Communication Style**: 
   - Keywords: style, tone, way of speaking, communicate, formal, casual, polite, direct.
   - Context: Statements about how the user likes to interact or be addressed.
   - Example: "I prefer a more casual tone in team communications."

5. **Learned Fact**: 
   - Keywords: learned, know, fact, information, discovered, realized, found out.
   - Context: Statements of new information or knowledge acquired during the conversation.
   - Example: "I learned that the capital of France is Paris."

6. **Project Knowledge**: 
   - Keywords: (specific to project domain, e.g., algorithm, framework, protocol, method).
   - Context: Statements about knowledge specific to the user's active project or domain of expertise.
   - Example: "The memory system uses a decay rate of 0.01 per month for low-access memories."

7. **General**: 
   - Default category for any information that does not fit the above types but is deemed important enough to store.
   - Example: User's favorite color, a memorable anecdote, etc.

Note: Classification is probabilistic; a memory may exhibit traits of multiple types. The system assigns the single best-fitting type based on rule weights and context.

---
*End of Memory Taxonomy Document*