"""
Memory Layer implementation using the persistence layer.
Responsible for storing and managing memory objects.
"""

from memory_system.persistence import InMemoryStore

class MemoryLayer:
    def __init__(self):
        self.store = InMemoryStore()
        # We'll use a key format: f"memory:{userId}:{memoryId}"
        # Note: In a real system, we might have separate indexes for queries.
    
    def _make_key(self, userId, memoryId):
        return f"memory:{userId}:{memoryId}"
    
    def storeMemory(self, memory, userId):
        """
        Store a memory object.
        memory: object with at least id (optional), userId, type, content, importance, confidence, source.
        If memory.id is None or empty, we generate one.
        Returns the memoryId.
        """
        # Ensure memory has an ID
        memory_id = getattr(memory, 'id', None)
        if not memory_id:
            memory_id = self.store.generate_id()
            # Set the ID on the memory object if possible
            if hasattr(memory, 'id'):
                memory.id = memory_id
        # Ensure the memory's userId matches the parameter (security)
        if getattr(memory, 'userId', None) != userId:
            # For safety, we override or raise? We'll override to match userId.
            memory.userId = userId
        # Save the memory object
        key = self._make_key(userId, memory_id)
        self.store.save(key, memory)
        return memory_id
    
    def getMemory(self, memoryId, userId):
        """Retrieve a memory by ID and userId."""
        key = self._make_key(userId, memoryId)
        return self.store.get(key)
    
    def updateMemory(self, memoryId, userId, updates):
        """
        Update a memory's fields.
        updates: dict of fields to change (e.g., {'importance': 0.9})
        Returns True if updated, False if not found.
        """
        key = self._make_key(userId, memoryId)
        mem = self.store.get(key)
        if mem is None:
            return False
        # Apply updates
        for field, value in updates.items():
            if hasattr(mem, field):
                setattr(mem, field, value)
            else:
                # If it's a dict-like object, we could assign, but we assume object with attributes
                pass
        # Save the updated object back
        self.store.save(key, mem)
        return True
    
    def deleteMemory(self, memoryId, userId):
        """Delete a memory by ID and userId."""
        key = self._make_key(userId, memoryId)
        return self.store.delete(key)
    
    def queryMemories(self, userId, queryText, limit=10, minImportance=0.0):
        """
        Query memories for a user by keyword in content.
        Returns a list of memory objects matching the criteria.
        Note: This is a simple linear scan; in a real system we would use indexes.
        """
        results = []
        query_lower = queryText.lower()
        # Scan all memories for this user
        # We'll scan by prefix: f"memory:{userId}:"
        prefix = f"memory:{userId}:"
        for key, mem in self.store.scan(prefix):
            # mem is the memory object
            # Check if it matches the query and importance
            content = getattr(mem, 'content', '')
            if query_lower in content.lower():
                importance = getattr(mem, 'importance', 0.0)
                if importance >= minImportance:
                    results.append(mem)
        # Sort by importance descending (highest first)
        results.sort(key=lambda x: getattr(x, 'importance', 0.0), reverse=True)
        # Apply limit
        return results[:limit]
    
    def addMemory(self, userId, content, memory_type, provenance, importance=0.5, confidence=0.8):
        """
        Convenience method to create and store a memory.
        Returns the memoryId.
        """
        # Create a simple memory object
        from types import SimpleNamespace
        memory = SimpleNamespace(
            id=None,  # will be generated
            userId=userId,
            type=memory_type,
            content=content,
            importance=importance,
            confidence=confidence,
            source=provenance
        )
        return self.storeMemory(memory, userId)
    
    def getAllMemoriesForUser(self, userId):
        """Return all memories for a given user."""
        prefix = f"memory:{userId}:"
        return [mem for key, mem in self.store.scan(prefix)]
    
    def forgetMemory(self, memoryId, userId):
        """Forget (delete) a memory."""
        return self.deleteMemory(memoryId, userId)
    
    def decayMemories(self, decayRate, daysThreshold):
        """
        Apply decay to memories.
        For simplicity, we decay all memories for all users by decayRate.
        In a real system, we would consider lastAccessed and accessCount.
        Returns the number of memories decayed.
        """
        count = 0
        # Scan all memories
        for key, mem in self.store.scan():  # scan all
            # Check if it's a memory key (our format)
            if key.startswith("memory:"):
                importance = getattr(mem, 'importance', 0.0)
                if importance > 0:
                    new_importance = max(0.0, importance * (1 - decayRate))
                    setattr(mem, 'importance', new_importance)
                    # Save the updated memory
                    self.store.save(key, mem)
                    count += 1
        return count