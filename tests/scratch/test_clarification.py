import sys
import os
import json

workspace_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, workspace_root)

from src.factory.dark_factory_orchestrator import DarkFactoryOrchestrator

def main():
    print("Testing Karpathy Clarification Gate...")
    orchestrator = DarkFactoryOrchestrator()
    
    # Create dummy ticket
    dummy_ticket = {
        "ticket_id": "TKT-VAGUE",
        "status": "Pending",
        "technical_specification": "build a button that does something cool",
        "target_files": [],
        "retry_count": 0,
        "error_log": None
    }
    
    # Force into queue
    orchestrator.save_queue([dummy_ticket])
    
    # Process
    result = orchestrator.process_next_ticket(workspace_root)
    
    if hasattr(orchestrator, "mcp_process") and orchestrator.mcp_process:
        orchestrator.mcp_process.terminate()
        
    if result == "CLARIFICATION_REQUESTED":
        print("SUCCESS: Planner halted and requested clarification.")
        sys.exit(0)
    else:
        print("FAILED: Planner did not request clarification.")
        sys.exit(1)

if __name__ == "__main__":
    main()
