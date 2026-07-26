# agents/base_agent.py

from typing import List, Dict, Any

class BaseAgent:
    def __init__(self, name: str, orchestrator: Any = None):
        self.name = name
        self.orchestrator = orchestrator
        self.message_history: List[Dict[str, Any]] = []

    def receive_message(self, sender: str, content: str, context: Dict[str, Any] = None):
        """Receives a message from another agent or orchestrator."""
        message = {
            "sender": sender,
            "content": content,
            "context": context or {}
        }
        self.message_history.append(message)
        print(f"[{self.name}] Received message from {sender}: {content[:100]}...")

    def execute(self, task: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Executes a specialized task and returns the result."""
        raise NotImplementedError("Each agent must implement its own execute method.")
