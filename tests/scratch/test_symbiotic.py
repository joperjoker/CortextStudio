import sys
import os

workspace_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, workspace_root)

from src.factory.vector_memory import VectorMemory
from src.factory.dark_factory_orchestrator import DarkFactoryOrchestrator

def main():
    print("Testing Symbiotic Routing...")
    db_path = os.path.join(workspace_root, "memory", "factory_vectors.json")
    vm = VectorMemory(db_path)
    
    mock_error = "Mock Android Compilation Error: Unresolved reference: compose"
    mock_solution = {
        "error_pattern": mock_error,
        "resolving_action": "Added compose dependencies to build.gradle.kts"
    }
    
    vm.insert(mock_error, mock_solution)
    
    orchestrator = DarkFactoryOrchestrator()
    original_call_mcp_tool = orchestrator.call_mcp_tool
    
    context_appended = []
    
    def patched_call_mcp_tool(method, params):
        if method in ["verify_android_test", "verify_flutter_test", "verify_sandbox"]:
            return mock_error
        if method == "query_factory_memory":
            return original_call_mcp_tool(method, params)
        if method == "verify_schema":
            return None # no schema error
        if method in ["verify_dart_analysis", "verify_kotlin_analysis", "verify_static_analysis"]:
            return None # no static analysis error
        return original_call_mcp_tool(method, params)
        
    orchestrator.call_mcp_tool = patched_call_mcp_tool
    
    def patched_handle_failure(ticket, queue, error_msg, project_path, archive_path):
        context_appended.append(error_msg)
        
    orchestrator._handle_failure = patched_handle_failure
    
    target_file_path = os.path.join(workspace_root, "scratch", "dummy_target.py")
    with open(target_file_path, "w") as f:
        f.write("dummy")

    dummy_ticket = {
        "ticket_id": "TKT-ANDROID",
        "status": "Pending",
        "technical_specification": "fix bug",
        "target_files": [target_file_path],
        "retry_count": 0,
        "error_log": None
    }
    
    orchestrator.save_queue([dummy_ticket])
    
    target_project = os.path.join(workspace_root, "src", "zazalaser") 
    orchestrator.process_next_ticket(target_project)
    
    if hasattr(orchestrator, "mcp_process") and orchestrator.mcp_process:
        orchestrator.mcp_process.terminate()
        
    if context_appended and "[SYMBIONT ROUTING]" in context_appended[0]:
        print("SUCCESS: Retrieved correct solution from vector memory.")
        sys.exit(0)
    else:
        print("FAILED: Vector memory solution was not appended.")
        if context_appended:
            print("Received context:", context_appended[0])
        sys.exit(1)

if __name__ == "__main__":
    main()
