import os
import sys
import json
import shutil
import builtins

workspace_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, workspace_root)

from src.factory.dark_factory_orchestrator import DarkFactoryOrchestrator

def test_review():
    val_gates_path = os.path.join(workspace_root, "src", "factory", "validation_gates.py")
    backup_path = val_gates_path + ".bak"
    shutil.copy(val_gates_path, backup_path)
    
    # Mock builtins.input to return 'N' to simulate aborting the commit
    original_input = builtins.input
    builtins.input = lambda prompt: 'N'

    try:
        with open(val_gates_path, "r") as f:
            content = f.read()
        content = content.replace('run_in_sandbox(["npm", "test"], target_directory, 120)', 'None')
        content = content.replace('run_in_sandbox(["npm", "run", "lint"], target_directory, 120)', 'None')
        with open(val_gates_path, "w") as f:
            f.write(content)
            
        orchestrator = DarkFactoryOrchestrator()
        
        # Override to bypass specific MCP calls for dry run
        original_call_mcp = orchestrator.call_mcp_tool
        def patched_call_mcp(method, params):
            if method == "verify_schema":
                return None
            if method == "execute_visual_test":
                return None
            if method == "grade_code_quality":
                return "PASSED"
            return original_call_mcp(method, params)
        orchestrator.call_mcp_tool = patched_call_mcp
        
        target_file_path = os.path.join(workspace_root, "src", "zazalaser", "src", "SimpleComponent.tsx")
        os.makedirs(os.path.dirname(target_file_path), exist_ok=True)
        with open(target_file_path, "w") as f:
            f.write("dummy")

        dummy_ticket = {
            "ticket_id": "TKT-REVIEW",
            "status": "Pending",
            "technical_specification": "Create a very simple component.",
            "target_files": [target_file_path],
            "retry_count": 0,
            "error_log": None
        }
        
        queue_data = {
            "execution_mode": "Review",
            "queue": [dummy_ticket]
        }
        
        orchestrator.save_queue(queue_data)
        
        target_project = os.path.join(workspace_root, "src", "zazalaser") 
        result = orchestrator.process_next_ticket(target_project)
        
        if hasattr(orchestrator, "mcp_process") and orchestrator.mcp_process:
            orchestrator.mcp_process.terminate()
            
        with open(os.path.join(workspace_root, "src", "factory", "factory_queue.json"), "r") as f:
            q = json.load(f)
            
        ticket = next(t for t in q["queue"] if t["ticket_id"] == "TKT-REVIEW")
        
        # result is False because we aborted commit by passing N
        assert result is False, "Expected False because commit was aborted."
        assert ticket["status"] == "Pending", "Ticket status should be reverted to Pending."
        
        print("Phase 3 Verification: Success")
        sys.exit(0)
            
    finally:
        shutil.move(backup_path, val_gates_path)
        builtins.input = original_input

if __name__ == "__main__":
    test_review()
