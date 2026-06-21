class ChatInterface:
    """Console-based chat interface for the memory system demo."""
    
    def __init__(self):
        self.messages = []
    
    def display_message(self, message: str):
        """Display a message to the user."""
        print(message)
        self.messages.append(("assistant", message))
    
    def get_user_input(self) -> str:
        """Get input from the user via console."""
        try:
            user_input = input("You: ")
            self.messages.append(("user", user_input))
            return user_input.strip()
        except (EOFError, KeyboardInterrupt):
            return "exit"