# agents/desktop_agent.py

from agents.base_agent import BaseAgent
from typing import Dict, Any

class DesktopAgent(BaseAgent):
    def __init__(self, orchestrator: Any = None):
        super().__init__("DesktopAgent", orchestrator)

    def execute(self, task: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        print(f"[{self.name}] Controlling desktop: {task}")
        return {"status": "success", "result": f"Executed desktop control for {task}"}
