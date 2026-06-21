# API Contracts

This document defines the abstract API contracts for the memory system layers. Contracts are described as method signatures with inputs, outputs, and error conditions. They are implementation-agnostic (language-agnostic) and trace to requirements and invariants.

## 1. Context Layer API

### captureTurn
- **Input**: 
  - userId: string
  - sessionId: string
  - utterances: list of {speaker: "user"|"system", text: string, timestamp: datetime}
  - contextFlags: map (optional, e.g., {isExplicitFeedback: boolean})
- **Output**: captureId: string (identifier for the capture artifact)
- **Errors**: 
  - INVALID_INPUT (missing userId/utterances)
  - STORAGE_FAILURE (if capture artifact cannot be persisted temporarily)
- **Traces to**: FR1 (capture), NFR1 (latency), FR8 (userId scoping)

### getWorkingMemory
- **Input**: 
  - userId: string
  - sessionId: string
- **Output**: workingMemory: string (current turn context summary)
- **Errors**: INVALID_INPUT, NOT_FOUND
- **Traces to**: FR1 (capture implicit), FR6 (compose uses working memory)

### getSessionMemory
- **Input**: 
  - userId: string
  - sessionId: string
- **Output**: sessionMemory: string (summary of session so far)
- **Errors**: INVALID_INPUT, NOT_FOUND
- **Traces to**: FR1, FR6

### composeContext
- **Input**: 
  - userId: string
  - retrievedMemories: list of MemoryObject (see Data Model)
  - maxTokens: integer
  - formatHint: string (e.g., "bullet", "paragraph")
- **Output**: contextString: string
- **Errors**: 
  - INVALID_INPUT (maxTokens <=0)
  - COMPOSITION_FAILURE (e.g., formatting error)
- **Traces to**: FR6 (compose), NFR1 (latency), FR5 (relevance via input memories)

### provideFeedback
- **Input**: 
  - userId: string
  - feedbackType: string (e.g., "correction", "rating", "continuation")
  - feedbackContent: string
  - relatedMemoryIds: list of string (optional)
- **Output**: feedbackId: string
- **Errors**: INVALID_INPUT, PROCESSING_FAILURE
- **Traces to**: FR10 (feedback for improvement), FR7 (reflect influences memory)

## 2. Memory Layer API

### storeMemory
- **Input**: 
  - memory: MemoryObject (without id; system generates id)
  - userId: string (must match memory.userId)
- **Output**: memoryId: string
- **Errors**: 
  - INVALID_INPUT (missing fields, userId mismatch)
  - VALIDATION_FAILURE (violates schema or invariants)
  - STORAGE_FAILURE
  - GOVERNANCE_REJECT (if governance layer blocks)
- **Traces to**: FR2, FR3, FR4, FR9, I1-I10, NFR3, NFR4

### getMemory
- **Input**: 
  - memoryId: string
  - userId: string (for ownership check)
- **Output**: memory: MemoryObject
- **Errors**: 
  - INVALID_INPUT
  - NOT_FOUND
  - UNAUTHORIZED (userId does not own memory)
- **Traces to**: FR4 (persist), FR9 (provenance), NFR4 (inspect), I2 (no cross-user)

### updateMemory
- **Input**: 
  - memoryId: string
  - userId: string
  - updates: map (fields allowed: content, importance, confidence, type, source)
- **Output**: success: boolean
- **Errors**: 
  - INVALID_INPUT
  - UNAUTHORIZED
  - VALIDATION_FAILURE
  - STORAGE_FAILURE
- **Traces to**: FR10 (reflection updates), FR3 (importance), FR9 (provenance unchanged), I1-I6

### deleteMemory
- **Input**: 
  - memoryId: string
  - userId: string
- **Output**: success: boolean
- **Errors**: 
  - INVALID_INPUT
  - UNAUTHORIZED
  - STORAGE_FAILURE
- **Traces to**: FR7 (forgetting), FR8 (leak prevention), NFR4, S2, I4

### queryMemories
- **Input**: 
  - userId: string
  - query: string (text)
  - limit: integer
  - minImportance: float (default 0.0)
  - includeVectors: boolean (optional)
- **Output**: memories: list of MemoryObject
- **Errors**: 
  - INVALID_INPUT
  - UNAUTHORIZED
  - QUERY_FAILURE
- **Traces to**: FR5 (retrieve), NFR1 (latency), NFR2 (no leakage via userId), I9

## 3. Retrieval Layer API

### retrieve
- **Input**: 
  - userId: string
  - queryText: string
  - limit: integer (default 10)
  - retrievalOptions: map (e.g., {useVector:true, useKeyword:true, useGraph:true})
- **Output**: 
  - memories: list of MemoryObject
  - retrievalMetadata: map (e.g., {latencyMs: integer, sourcesUsed: list})
- **Errors**: 
  - INVALID_INPUT
  - UNAUTHORIZED
  - QUERY_TIMEOUT
  - NO_RESULTS (empty list is valid; this is for system errors)
- **Traces to**: FR5 (retrieve relevant), FR6 (compose), NFR1 (<100ms), NFR2 (no leakage via userId), FR7 (decay via importance), MQ9 (updates affect retrieval), I9

## 4. Governance Layer API

### validateMemory
- **Input**: 
  - memory: MemoryObject
  - userId: string
  - operation: string (e.g., "STORE", "UPDATE")
- **Output**: 
  - isValid: boolean
  - reason: string (if invalid)
  - sanitizedMemory: MemoryObject (optional, if adjustments made)
- **Errors**: 
  - INVALID_INPUT
  - VALIDATION_ERROR
- **Traces to**: All NFRs (especially S1-S10, NFR2, NFR11), I1-I10, FR9 (provenance), FR8 (leak)

### applyPolicy
- **Input**: 
  - policyType: string (e.g., "DECAY", "DATA_MINIMIZATION", "CONSENT_CHECK")
  - context: map (operation-specific)
- **Output**: policyResult: map (e.g., {action: "ALLOW"/"DENY"/"MODIFY", details})
- **Errors**: 
  - INVALID_INPUT
  - POLICY_ERROR
- **Traces to**: S1-S10, NFR5-12, FR7, FR10, FR3

### auditLog
- **Input**: 
  - userId: string
  - operation: string
  - memoryId: string (optional)
  - details: map
  - outcome: string
- **Output**: logId: string
- **Errors**: 
  - INVALID_INPUT
  - LOGGING_FAILURE
- **Traces to**: S7, NFR12

## 5. Reflection Layer API

### analyzeFeedback
- **Input**: 
  - userId: string
  - feedbackId: string (from Context Layer provideFeedback)
  - relatedMemories: list of MemoryObject (used in the turn)
  - llmOutput: string
- **Output**: 
  - signals: list of {memoryId: string, importanceDelta: float, confidenceDelta: float, correction: string (optional), reason: string}
- **Errors**: 
  - INVALID_INPUT
  - PROCESSING_FAILURE
- **Traces to**: FR10 (improve through feedback), FR7 (forget/decay via importanceDelta), MQ9, FR3

### updateModel
- **Input**: 
  - userId: string
  - trainingSignals: list of {memoryId: string, outcome: string (e.g., "useful", "misleading")}
- **Output**: updateId: string
- **Errors**: 
  - INVALID_INPUT
  - TRAINING_FAILURE
- **Traces to**: FR10 (continuous improvement), MQ1-MQ4 (quality metrics)

---
*End of API Contracts*