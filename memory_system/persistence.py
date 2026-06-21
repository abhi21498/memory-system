class InMemoryStore:
    """Simple in‑memory key‑value storage for memory objects."""
    
    def __init__(self):
        self._store = {}  # key -> value
        self._next_id = 1  # for generating unique IDs if needed
    
    def save(self, key, value):
        """Save a value under the given key."""
        self._store[key] = value
        return True
    
    def get(self, key):
        """Retrieve a value by key. Returns None if not found."""
        return self._store.get(key)
    
    def delete(self, key):
        """Delete a value by key. Returns True if deleted, False if not found."""
        if key in self._store:
            del self._store[key]
            return True
        return False
    
    def update(self, key, value):
        """Update a value under the given key. Returns True if key existed, False otherwise."""
        if key in self._store:
            self._store[key] = value
            return True
        return False
    
    def scan(self, prefix=None):
        """
        Scan keys matching a prefix (if prefix is None, return all).
        Returns a list of (key, value) tuples.
        """
        if prefix is None:
            return list(self._store.items())
        else:
            return [(k, v) for k, v in self._store.items() if k.startswith(prefix)]
    
    def generate_id(self):
        """Generate a unique ID (for use by upper layers)."""
        uid = f"id_{self._next_id}"
        self._next_id += 1
        return uid