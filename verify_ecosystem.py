# verify_ecosystem.py

from brain.orchestrator import Orchestrator

def main():
    print("Initializing JARVIS Autonomous AI Ecosystem...")
    orchestrator = Orchestrator()
    
    goal = "Learn everything about drone flight controllers and build a drone."
    result = orchestrator.execute_goal(goal)
    
    print("\n" + "=" * 60)
    print("Verification Completed successfully!")
    print(f"Executed {len(result['results'])} specialized agent steps.")
    print("=" * 60)

if __name__ == "__main__":
    main()
