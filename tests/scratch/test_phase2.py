import sys
import os
import json

workspace_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, workspace_root)

from src.factory.dark_factory_orchestrator import DarkFactoryOrchestrator

def main():
    print("Testing Phase 2: AI Studio Synchroniser")
    
    mock_project_path = os.path.join(workspace_root, "src", "mock_project")
    os.makedirs(mock_project_path, exist_ok=True)
    studio_file = os.path.join(mock_project_path, "ai_studio_export.json")
    with open(studio_file, "w") as f:
        json.dump({
            "system_instructions": "Be a helpful assistant.",
            "logic_chains": ["Chain A"],
            "tested_parameters": {"temp": 0.7}
        }, f)
        
    orchestrator = DarkFactoryOrchestrator()
    try:
        result_str = orchestrator.call_mcp_tool(
            "fetch_prototyped_logic", 
            {"project_path": mock_project_path}
        )
        print("Success! Result returned:", result_str)
        result = json.loads(result_str)
        if result.get("system_instructions") == "Be a helpful assistant.":
            sys.exit(0)
        else:
            sys.exit(1)
    except Exception as e:
        print(f"Failed: {e}")
        sys.exit(1)
    finally:
        if hasattr(orchestrator, "mcp_process") and orchestrator.mcp_process:
            orchestrator.mcp_process.terminate()

if __name__ == "__main__":
    main()
