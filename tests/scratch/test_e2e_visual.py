import sys
import os

workspace_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, workspace_root)

from src.factory.dark_factory_orchestrator import DarkFactoryOrchestrator

def main():
    print("Testing Visual Evaluator Dry Run...")
    
    orchestrator = DarkFactoryOrchestrator()
    original_call_mcp_tool = orchestrator.call_mcp_tool
    
    visual_test_called = False
    
    def patched_call_mcp_tool(method, params):
        nonlocal visual_test_called
        if method == "execute_visual_test":
            print(f"Visual Evaluator called with APK: {params.get('apk_path')}")
            visual_test_called = True
            return None # Simulate success
        if method == "verify_schema":
            return None
        if method in ["verify_kotlin_analysis", "verify_android_test", "backup_project"]:
            return None
        return original_call_mcp_tool(method, params)
        
    orchestrator.call_mcp_tool = patched_call_mcp_tool
    
    target_file_path = os.path.join(workspace_root, "src", "badmintonzaza", "app", "src", "main", "res", "layout", "activity_main.xml")
    os.makedirs(os.path.dirname(target_file_path), exist_ok=True)
    with open(target_file_path, "w") as f:
        f.write("<LinearLayout/>")

    dummy_ticket = {
        "ticket_id": "TKT-VISUAL-TEST",
        "status": "Pending",
        "technical_specification": "Change layout button color",
        "target_files": [target_file_path],
        "retry_count": 0,
        "error_log": None
    }
    
    orchestrator.save_queue([dummy_ticket])
    
    target_project = os.path.join(workspace_root, "src", "badmintonzaza") 
    orchestrator.process_next_ticket(target_project)
    
    if hasattr(orchestrator, "mcp_process") and orchestrator.mcp_process:
        orchestrator.mcp_process.terminate()
        
    if visual_test_called:
        print("SUCCESS: Visual Evaluator integrated and called.")
        sys.exit(0)
    else:
        print("FAILED: Visual Evaluator was not invoked.")
        sys.exit(1)

if __name__ == "__main__":
    main()
