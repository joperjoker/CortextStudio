import sys
import os

workspace_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, workspace_root)

from src.factory.dark_factory_orchestrator import DarkFactoryOrchestrator

def main():
    print("Testing Phase 1: Design Pipeline Ingestor")
    
    mock_project_path = os.path.join(workspace_root, "src", "mock_project")
    os.makedirs(mock_project_path, exist_ok=True)
    design_file = os.path.join(mock_project_path, "DESIGN.md")
    with open(design_file, "w") as f:
        f.write("# Pomelli Design System\nPrimary: #FF0000\nSecondary: #00FF00")
        
    orchestrator = DarkFactoryOrchestrator()
    try:
        result = orchestrator.call_mcp_tool(
            "parse_design_system", 
            {"project_path": mock_project_path, "framework": "react"}
        )
        print("Success! Result returned:", result)
        if "Tailwind CSS" in result:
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
