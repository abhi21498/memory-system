class Orchestrator:
    """Stub orchestrator that processes user messages and returns a plan."""
    
    def __init__(self):
        pass
    
    def process_message(self, user_id: str, session_id: str, message: str, context_flags: dict = None) -> dict:
        """
        Process a user message and return an orchestration plan.
        
        Args:
            user_id: The user's unique identifier.
            session_id: The current session identifier.
            message: The user's message text.
            context_flags: Optional flags (e.g., isExplicitFeedback).
            
        Returns:
            A dictionary representing the orchestration plan.
            For stub: return a simple plan indicating intent.
        """
        # Stub implementation: always return a RETRIEVE_AND_COMPOSE plan
        return {
            "intent": "RETRIEVE_AND_COMPOSE",
            "userId": user_id,
            "sessionId": session_id,
            "message": message,
            "contextFlags": context_flags or {},
            "steps": []  # To be filled by Planner Agent
        }