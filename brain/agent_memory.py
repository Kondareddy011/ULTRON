# brain/agent_memory.py

class AgentMemory:

    def __init__(self):

        self.current_goal = None

        self.current_plan = []

        self.completed_steps = []

        self.failed_steps = []


agent_memory = AgentMemory()