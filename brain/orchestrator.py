# brain/orchestrator.py

from typing import Dict, Any, List
from brain.planner import Planner
from brain.reasoning import ReasoningEngine
from brain.knowledge_graph import KnowledgeGraph
from memory.sqlite import SQLiteMemory
from memory.vector_db import MockVectorDB

# Import specialized agents
from agents.research_agent import ResearchAgent
from agents.knowledge_validation_agent import KnowledgeValidationAgent
from agents.coding_agent import CodingAgent
from agents.learning_agent import LearningAgent
from agents.critic_agent import CriticAgent
from agents.browser_agent import BrowserAgent
from agents.desktop_agent import DesktopAgent
from agents.vision_agent import VisionAgent
from agents.cad_agent import CadAgent
from agents.robotics_agent import RoboticsAgent
from agents.simulation_agent import SimulationAgent
from agents.testing_agent import TestingAgent

class Orchestrator:
    def __init__(self):
        self.planner = Planner()
        self.reasoning_engine = ReasoningEngine()
        self.knowledge_graph = KnowledgeGraph()
        self.sqlite_memory = SQLiteMemory()
        self.vector_db = MockVectorDB()

        # Initialize and register specialized agents
        self.agents = {
            "ResearchAgent": ResearchAgent(self),
            "KnowledgeValidationAgent": KnowledgeValidationAgent(self),
            "CodingAgent": CodingAgent(self),
            "LearningAgent": LearningAgent(self),
            "CriticAgent": CriticAgent(self),
            "BrowserAgent": BrowserAgent(self),
            "DesktopAgent": DesktopAgent(self),
            "VisionAgent": VisionAgent(self),
            "CadAgent": CadAgent(self),
            "RoboticsAgent": RoboticsAgent(self),
            "SimulationAgent": SimulationAgent(self),
            "TestingAgent": TestingAgent(self)
        }

    def execute_goal(self, goal: str) -> Dict[str, Any]:
        print(f"\n[Orchestrator] Starting processing of goal: '{goal}'")
        
        # 1. Generate execution plan
        plan = self.planner.generate_plan(goal)
        print(f"[Orchestrator] Generated plan: {[step['agent'] for step in plan]}")
        
        execution_results = []
        accumulated_context = {}
        
        # 2. Iterate through plan steps
        for step in plan:
            agent_name = step["agent"]
            task = step["task"]
            
            agent = self.agents.get(agent_name)
            if not agent:
                print(f"[Orchestrator] Error: Agent '{agent_name}' not found!")
                continue
                
            print(f"\n--- Running Step {step['step']}: {agent_name} -> {task} ---")
            
            # Execute agent task
            result = agent.execute(task, accumulated_context)
            
            # Validate results using Reasoning Engine
            evaluation = self.reasoning_engine.evaluate_result(task, result)
            if not evaluation["approved"]:
                print(f"[Orchestrator] Warning: Step rejected by reasoning engine! Reason: {evaluation['notes']}")
            
            # Save relevant outputs to accumulated context for subsequent agents
            if "data" in result:
                accumulated_context.update(result["data"])
            if "validated_facts" in result:
                accumulated_context["validated_facts"] = result["validated_facts"]
                # Store in Knowledge Graph & databases
                for fact in result["validated_facts"]:
                    self.knowledge_graph.add_concept(fact["fact"], {"confidence": fact["confidence_score"]})
                    self.sqlite_memory.store_knowledge(fact["fact"], str(fact), fact["confidence_score"])
                    self.vector_db.insert(fact["fact"], {"source": fact["source"]})
            
            execution_results.append({
                "step": step["step"],
                "agent": agent_name,
                "task": task,
                "result": result,
                "evaluation": evaluation
            })
            
        print("\n[Orchestrator] Goal execution completed successfully!")
        return {"status": "success", "results": execution_results}
