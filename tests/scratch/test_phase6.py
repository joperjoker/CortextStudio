import sys
import os
import json

workspace_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, workspace_root)

from src.factory.dark_factory_orchestrator import DarkFactoryOrchestrator

def main():
    print("Testing Phase 6: Ultimate E2E")
    
    import shutil
    val_gates_path = os.path.join(workspace_root, "src", "factory", "validation_gates.py")
    backup_path = val_gates_path + ".bak"
    shutil.copy(val_gates_path, backup_path)
    
    try:
        with open(val_gates_path, "r") as f:
            content = f.read()
        
        # Patch to return None for node sandbox to avoid needing npm
        content = content.replace('run_in_sandbox(["npm", "test"], target_directory, 120)', 'None')
        content = content.replace('run_in_sandbox(["npm", "run", "lint"], target_directory, 120)', 'None')
        
        with open(val_gates_path, "w") as f:
            f.write(content)
            
        orchestrator = DarkFactoryOrchestrator()
        
        original_call_mcp_tool = orchestrator.call_mcp_tool
        def patched_call_mcp_tool(method, params):
            if method == "verify_schema":
                return None
            if method == "execute_visual_test":
                print("Mocking execute_visual_test success.")
                return None
            return original_call_mcp_tool(method, params)
        orchestrator.call_mcp_tool = patched_call_mcp_tool
        
        target_file_path = os.path.join(workspace_root, "src", "zazalaser", "src", "AdvancedComponent.tsx")
        os.makedirs(os.path.dirname(target_file_path), exist_ok=True)
        with open(target_file_path, "w") as f:
            f.write("dummy")

        dummy_ticket = {
            "ticket_id": "TKT-ULTIMATE",
            "status": "Pending",
            "technical_specification": "Create component with specific visual design layout and deep thought complex backend logic.",
            "target_files": [target_file_path],
            "retry_count": 0,
            "error_log": None
        }
        
        orchestrator.save_queue([dummy_ticket])
        
        target_project = os.path.join(workspace_root, "src", "zazalaser") 
        orchestrator.process_next_ticket(target_project)
        
        if hasattr(orchestrator, "mcp_process") and orchestrator.mcp_process:
            orchestrator.mcp_process.terminate()
            
        with open(os.path.join(workspace_root, "src", "factory", "factory_queue.json"), "r") as f:
            q = json.load(f)
            
        if any(t["ticket_id"] == "TKT-ULTIMATE" and t["status"] == "Completed" for t in q):
            print("SUCCESS: Pipeline executed Archivist.")
            sys.exit(0)
        else:
            print("FAILED: Ticket did not reach Completed status.")
            sys.exit(1)
            
    finally:
        shutil.move(backup_path, val_gates_path)

if __name__ == "__main__":
    main()
