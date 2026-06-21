class LLMService:
    """Stub LLM service that returns a fixed response."""
    
    def __init__(self):
        pass
    
    def generate(self, prompt: str, max_tokens: int = 150) -> str:
        """
        Generate a response from the LLM given a prompt.
        
        Args:
            prompt: The prompt string (including context and user message).
            max_tokens: Maximum tokens to generate (unused in stub).
            
        Returns:
            A string representing the LLM's response.
        """
        # Stub implementation: return a fixed response that acknowledges the prompt
        return f"This is a mock LLM response to: '{prompt[:50]}...' (truncated)"