# agents/critic_agent.py

from agents.base_agent import BaseAgent
from typing import Dict, Any

class CriticAgent(BaseAgent):
    def __init__(self, orchestrator: Any = None):
        super().__init__("CriticAgent", orchestrator)

    def execute(self, task: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        print(f"[{self.name}] Criticizing output for: {task}")
        # Analyzes proposed plans or generated code/data for gaps, edge cases, safety risks
        review_comments = [
            "Ensure the PID integral term has anti-windup protection to prevent drone instability.",
            "Verify sensor latency specifications to tune the derivative filter correctly."
        ]
        return {
            "status": "success",
            "approved": len(review_comments) == 0,
            "suggestions": review_comments
        }
