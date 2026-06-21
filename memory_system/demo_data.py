"""
Demo data layer for the memory system.
Provides helper functions to create sample memories and run a demo scenario.
Uses the real Memory Layer and mocks for other layers to allow demo execution
without full implementations of Retrieval, Reflection, Governance, Context.
"""

from memory_system.memory_layer import MemoryLayer
from memory_system.mock_services import MockRetrievalLayer, MockReflectionLayer, MockGovernanceLayer, MockContextLayer
from memory_system.llm import LLMService

class DemoDataLayer:
    def __init__(self):
        # Use the real Memory Layer (with persistence)
        self.memory = MemoryLayer()
        # Use mocks for other layers, but pass the real memory layer to RetrievalMock
        self.retrieval = MockRetrievalLayer(memory_layer=self.memory)
        self.reflection = MockReflectionLayer()
        self.governance = MockGovernanceLayer()
        self.context = MockContextLayer()
        self.llm = LLMService()
        self.user_id = "demo_user_001"
    
    def run_demo_scenario(self):
        """Run the end‑to‑end demo scenario showing memory capture, retrieval, composition, feedback, forgetting, and decay."""
        print("=== Memory System Demo Scenario ===\n")
        
        # --- Conversation 1: User shares preferences and goals ---
        print("--- Conversation 1 ---")
        # Store a preference
        pref_id = self.memory.addMemory(
            userId=self.user_id,
            content="User prefers to communicate in a formal tone.",
            memory_type="user_preference",
            provenance="convo_001",
            importance=0.8,
            confidence=0.9
        )
        print(f"Stored preference memory (ID: {pref_id[:8] if pref_id else 'None'}...)")
        
        # Store a long-term goal
        goal_id = self.memory.addMemory(
            userId=self.user_id,
            content="User's long-term goal is to become a senior software engineer at a product-based company.",
            memory_type="long_term_goal",
            provenance="convo_001",
            importance=0.9,
            confidence=0.95
        )
        print(f"Stored goal memory (ID: {goal_id[:8] if goal_id else 'None'}...)")
        
        # Store an active project
        project_id = self.memory.addMemory(
            userId=self.user_id,
            content="User is currently working on a memory system project for office work.",
            memory_type="active_project",
            provenance="convo_001",
            importance=0.7,
            confidence=0.85
        )
        print(f"Stored project memory (ID: {project_id[:8] if project_id else 'None'}...)\n")
        
        # --- Conversation 2: User asks for help ---
        print("--- Conversation 2 (Later) ---")
        query = "draft email manager memory system project"
        print(f"User: Can you help me draft an email to my manager about the memory system project?")
        print(f"Query: '{query}'\n")
        
        # Retrieve relevant memories (using mock retrieval layer)
        retrieved_memories, retrieval_meta = self.retrieval.retrieve(
            userId=self.user_id,
            queryText=query,
            limit=5
        )
        print(f"Retrieved {len(retrieved_memories)} relevant memories (latency: {retrieval_meta.get('latencyMs')}ms):")
        for i, mem in enumerate(retrieved_memories, 1):
            # mem is a dict from the mock retrieval layer
            print(f"  {i}. [{mem.get('type', '?')}] {mem.get('content', '')} (importance: {mem.get('importance', 0):.2f})")
        print()
        
        # Compose context for the LLM (using mock context layer)
        context = self.context.composeContext(
            userId=self.user_id,
            retrievedMemories=retrieved_memories,
            maxTokens=200,
            formatHint="bullet"
        )
        print(f"Context for LLM:\n{context}\n")
        
        # Simulate LLM generating a response using the context
        llm_prompt = f"Context:\n{context}\n\nUser query: {query}\n\nGenerate a helpful response."
        llm_response = self.llm.generate(llm_prompt, max_tokens=150)
        print(f"LLM (using context): {llm_response}\n")
        
        # --- Conversation 3: User provides feedback and updates ---
        print("--- Conversation 3 (Next Day) ---")
        print("User: Actually, I've decided I prefer a more casual tone in team communications.")
        # Add new memory (updated preference)
        new_pref_id = self.memory.addMemory(
            userId=self.user_id,
            content="User now prefers a more casual tone in team communications, though still formal with management.",
            memory_type="user_preference",
            provenance="convo_003",
            importance=0.8,
            confidence=0.9
        )
        print(f"Stored updated preference memory (ID: {new_pref_id[:8] if new_pref_id else 'None'}...)\n")
        
        # Show all memories for this user to see how preferences evolve
        print("--- All Memories for User ---")
        all_memories = self.memory.getAllMemoriesForUser(self.user_id)
        for mem in all_memories:
            print(f"[{getattr(mem, 'type', '?')}] {getattr(mem, 'content', '')}")
            print(f"  Importance: {getattr(mem, 'importance', 0):.2f}")
        print()
        
        # --- Demonstrating Forgetting ---
        print("--- Demonstrating Forgetting ---")
        print(f"User wants to forget the initial formal preference memory (ID: {pref_id[:8] if pref_id else 'None'}...)")
        forgot = self.memory.forgetMemory(pref_id, self.user_id)
        print(f"Memory forgotten: {forgot}")
        remaining_memories = self.memory.getAllMemoriesForUser(self.user_id)
        print(f"Memories after forgetting: {len(remaining_memories)}\n")
        
        # --- Demonstrating Memory Decay ---
        print("--- Demonstrating Memory Decay ---")
        print("Applying memory decay (simulating 60 days passage, low access memories decay faster)...")
        # For demo, we apply decay to all memories
        decayed_count = self.memory.decayMemories(decayRate=0.05, daysThreshold=30)
        print(f"Decayed {decayed_count} memories.")
        print("Memories after decay:")
        decayed_memories = self.memory.getAllMemoriesForUser(self.user_id)
        for mem in decayed_memories:
            print(f"  [{getattr(mem, 'type', '?')}] {getattr(mem, 'content', '')} (importance: {getattr(mem, 'importance', 0):.2f})")
        print()
        
        print("=== Demo Scenario Complete ===")

def run_demo():
    """Entry point to run the demo."""
    demo = DemoDataLayer()
    demo.run_demo_scenario()

if __name__ == "__main__":
    run_demo()