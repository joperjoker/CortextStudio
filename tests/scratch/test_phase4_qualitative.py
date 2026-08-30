import sys
import os
import json
import shutil

workspace_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, workspace_root)

from src.factory.dark_factory_orchestrator import DarkFactoryOrchestrator

def main():
    print("Testing Phase 4: Qualitative Evaluator")
    
    val_gates_path = os.path.join(workspace_root, "src", "factory", "validation_gates.py")
    backup_path = val_gates_path + ".bak"
    shutil.copy(val_gates_path, backup_path)
    
    try:
        with open(val_gates_path, "r") as f:
            content = f.read()
        content = content.replace('run_in_sandbox(["npm", "test"], target_directory, 120)', 'None')
        content = content.replace('run_in_sandbox(["npm", "run", "lint"], target_directory, 120)', 'None')
        with open(val_gates_path, "w") as f:
            f.write(content)
            
        orchestrator = DarkFactoryOrchestrator()
        
        # Override to ensure generator_out contains "OverEngineered"
        original_simulate_llm = orchestrator.simulate_llm
        def patched_simulate_llm(prompt, sys_prompt):
            if "Coder" in sys_prompt or "Developer" in sys_prompt:
                return "This is an OverEngineered solution using AbstractSingletonProxyFactoryBean"
            return original_simulate_llm(prompt, sys_prompt)
        orchestrator.simulate_llm = patched_simulate_llm
        
        original_call_mcp = orchestrator.call_mcp_tool
        def patched_call_mcp(method, params):
            if method == "verify_schema":
                return None
            if method == "execute_visual_test":
                return None
            return original_call_mcp(method, params)
        orchestrator.call_mcp_tool = patched_call_mcp
        
        target_file_path = os.path.join(workspace_root, "src", "zazalaser", "src", "SimpleComponent.tsx")
        os.makedirs(os.path.dirname(target_file_path), exist_ok=True)
        with open(target_file_path, "w") as f:
            f.write("dummy")

        dummy_ticket = {
            "ticket_id": "TKT-GRADE",
            "status": "Pending",
            "technical_specification": "Create a very simple component.",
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
            
        ticket = next(t for t in q if t["ticket_id"] == "TKT-GRADE")
        if ticket["error_log"] and "FAILED: Code violates Simplicity First constraint" in ticket["error_log"]:
            print("Success! Over-engineered code was blocked.")
            sys.exit(0)
        else:
            print("Failed: Grading did not block the code.")
            sys.exit(1)
            
    finally:
        shutil.move(backup_path, val_gates_path)

if __name__ == "__main__":
    main()
