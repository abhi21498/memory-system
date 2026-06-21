"""
Mock implementations of the memory system layers for testing and demo.
Each mock returns predictable data to allow end-to-end flow verification.
"""

class MockMemoryLayer:
    def __init__(self):
        self.memories = {}  # (userId, memoryId) -> dict representing memory
        self.next_id = 1
    
    def storeMemory(self, memory, userId):
        # memory is expected to be an object with attributes: content, type, importance, confidence, source
        # For simplicity, we'll treat it as a dict or object with .getattr
        memoryId = f"mock_mem_{self.next_id}"
        self.next_id += 1
        self.memories[(userId, memoryId)] = {
            "id": memoryId,
            "userId": userId,
            "type": getattr(memory, 'type', 'general'),
            "content": getattr(memory, 'content', str(memory)),
            "importance": float(getattr(memory, 'importance', 0.5)),
            "confidence": float(getattr(memory, 'confidence', 0.8)),
            "source": getattr(memory, 'source', 'demo'),
            "createdAt": None,  # In real implementation, would be timestamp
            "updatedAt": None,
            "accessCount": 0,
            "lastAccessed": None
        }
        return memoryId
    
    def getMemory(self, memoryId, userId):
        key = (userId, memoryId)
        return self.memories.get(key)
    
    def updateMemory(self, memoryId, userId, updates):
        key = (userId, memoryId)
        if key in self.memories:
            self.memories[key].update(updates)
            return True
        return False
    
    def deleteMemory(self, memoryId, userId):
        key = (userId, memoryId)
        if key in self.memories:
            del self.memories[key]
            return True
        return False
    
    def queryMemories(self, userId, queryText, limit=10, minImportance=0.0):
        # Simple keyword match in content (case-insensitive)
        results = []
        query_lower = queryText.lower()
        for (uid, mid), mem in self.memories.items():
            if uid != userId:
                continue
            if query_lower in mem["content"].lower():
                if mem["importance"] >= minImportance:
                    results.append(mem)
        # Sort by importance descending
        results.sort(key=lambda x: x["importance"], reverse=True)
        return results[:limit]
    
    def addMemory(self, userId, content, memory_type, provenance, importance=0.5, confidence=0.8):
        # Create a simple object to pass to storeMemory
        from types import SimpleNamespace
        memory = SimpleNamespace(
            content=content,
            type=memory_type,
            importance=importance,
            confidence=confidence,
            source=provenance
        )
        return self.storeMemory(memory, userId)
    
    def getAllMemoriesForUser(self, userId):
        return [mem for (uid, mid), mem in self.memories.items() if uid == userId]
    
    def forgetMemory(self, memoryId, userId):
        return self.deleteMemory(memoryId, userId)
    
    def decayMemories(self, decayRate, daysThreshold):
        # For mock, reduce importance of all memories by decayRate (simplified)
        count = 0
        for mem in self.memories.values():
            if mem["importance"] > 0:
                mem["importance"] = max(0.0, mem["importance"] * (1 - decayRate))
                count += 1
        return count

class MockRetrievalLayer:
    def __init__(self, memory_layer=None):
        self.memory_layer = memory_layer or MockMemoryLayer()
    
    def retrieve(self, userId, queryText, limit=10, retrievalOptions=None):
        # Use the memory layer's queryMemories and return with metadata
        memories = self.memory_layer.queryMemories(userId, queryText, limit, minImportance=0.0)
        # For mock, we'll return the memories as is (list of dicts) and simple metadata
        retrieval_metadata = {
            "latencyMs": 10,  # mock latency
            "sourcesUsed": ["keyword"]  # mock: we only use keyword search
        }
        return memories, retrieval_metadata

class MockReflectionLayer:
    def __init__(self):
        pass
    
    def analyzeFeedback(self, userId, feedbackId, relatedMemories, llmOutput):
        """
        For mock: 
        - userId: string
        - feedbackId: string (from ContextLayer.provideFeedback)
        - relatedMemories: list of memory IDs (strings) that were used in the turn
        - llmOutput: string (the LLM's output)
        Returns a list of signals, each signal is a dict with:
          memoryId, importanceDelta, confidenceDelta, correction (optional), reason
        """
        signals = []
        # Simple mock: if there are related memories, boost their importance slightly
        for memId in relatedMemories:
            signals.append({
                "memoryId": memId,
                "importanceDelta": 0.1,  # increase importance by 0.1
                "confidenceDelta": 0.05, # slight confidence increase
                "correction": None,      # no specific correction in this mock
                "reason": "Mock reflection: feedback reinforced memory"
            })
        return signals
    
    def updateModel(self, userId, trainingSignals):
        # Mock: return a fake update ID
        return "mock_update_id_" + str(hash(str(trainingSignals)))[-6:]

class MockGovernanceLayer:
    def __init__(self):
        self.audit_log = []
        self.next_log_id = 1
    
    def validateMemory(self, memory, userId, operation):
        """
        Validate a memory object before storing/updating.
        memory: dict or object with at least: userId, source, importance, type
        Returns: (isValid: bool, reason: str, sanitizedMemory: memory or None)
        """
        # Check userId matches
        mem_userId = getattr(memory, 'userId', None) or (memory.get('userId') if isinstance(memory, dict) else None)
        if mem_userId != userId:
            return False, "UserId does not match memory's userId", None
        # Check source non-empty
        source = getattr(memory, 'source', None) or (memory.get('source') if isinstance(memory, dict) else None)
        if not source or str(source).strip() == "":
            return False, "Source is empty or missing", None
        # Check importance in [0,1]
        importance = getattr(memory, 'importance', None) or (memory.get('importance') if isinstance(memory, dict) else None)
        try:
            importance_f = float(importance)
            if not (0.0 <= importance_f <= 1.0):
                return False, f"Importance {importance_f} is out of range [0.0, 1.0]", None
        except (ValueError, TypeError):
            return False, "Importance is not a valid number", None
        # Check type is in allowed enum (we'll accept any non-empty string for mock)
        mem_type = getattr(memory, 'type', None) or (memory.get('type') if isinstance(memory, dict) else None)
        if not mem_type or str(mem_type).strip() == "":
            return False, "Type is empty or missing", None
        # All good
        return True, "", memory
    
    def applyPolicy(self, policyType, context):
        """
        Apply a governance policy.
        policyType: string like "DECAY", "DATA_MINIMIZATION", "CONSENT_CHECK"
        context: dict with policy-specific data
        Returns: dict with keys: action ("ALLOW"/"DENY"/"MODIFY"), details
        """
        if policyType == "DECAY":
            # In mock, we'll just allow and note that decay would be applied
            return {"action": "ALLOW", "details": "Decay policy applied (mock)"}
        elif policyType == "DATA_MINIMIZATION":
            # Reject memories with low importance
            importance = context.get("importance", 0.5)
            if importance < 0.1:
                return {"action": "DENY", "details": f"Importance {importance} below threshold 0.1"}
            else:
                return {"action": "ALLOW", "details": f"Importance {importance} sufficient"}
        elif policyType == "CONSENT_CHECK":
            # For mock, always allow
            return {"action": "ALLOW", "details": "Consent given (mock)"}
        else:
            # Unknown policy: allow by default
            return {"action": "ALLOW", "details": f"Unknown policy {policyType}, allowing"}
    
    def auditLog(self, userId, operation, memoryId, details, outcome):
        """
        Create an audit log entry.
        Returns: logId (string)
        """
        logId = f"mock_log_{self.next_log_id}"
        self.next_log_id += 1
        log_entry = {
            "logId": logId,
            "userId": userId,
            "operation": operation,
            "memoryId": memoryId,
            "details": details,
            "outcome": outcome,
            "timestamp": "mock_timestamp"  # In real implementation, would be actual timestamp
        }
        self.audit_log.append(log_entry)
        return logId

class MockContextLayer:
    def __init__(self):
        pass
    
    def composeContext(self, userId, retrievedMemories, maxTokens=200, formatHint="bullet"):
        """
        Compose retrieved memories into a string suitable for LLM context.
        userId: string (for logging, not used in composition)
        retrievedMemories: list of memory objects (dicts) with at least: type, content, source
        maxTokens: approximate maximum tokens (we'll approximate by words)
        formatHint: "bullet" or "paragraph"
        Returns: formatted string
        """
        if not retrievedMemories:
            return ""
        
        lines = []
        for mem in retrievedMemories:
            # Extract fields with defaults
            mem_type = getattr(mem, 'type', None) or (mem.get('type') if isinstance(mem, dict) else 'unknown')
            mem_content = getattr(mem, 'content', None) or (mem.get('content') if isinstance(mem, dict) else '')
            mem_source = getattr(mem, 'source', None) or (mem.get('source') if isinstance(mem, dict) else 'unknown')
            
            # Format as bullet or paragraph item
            if formatHint == "bullet":
                line = f"- [{mem_type}] {mem_content} (source: {mem_source})"
            else:  # paragraph
                line = f"[{mem_type}] {mem_content} (source: {mem_source})"
            lines.append(line)
        
        # Join lines
        if formatHint == "bullet":
            context = "\n".join(lines)
        else:
            context = " ".join(lines)
        
        # Truncate by maxTokens (rough approximation: split by words)
        if maxTokens > 0:
            words = context.split()
            if len(words) > maxTokens:
                truncated = " ".join(words[:maxTokens]) + "..."
                context = truncated
        
        return context