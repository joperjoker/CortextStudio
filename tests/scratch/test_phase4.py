import sys
import os
import json

workspace_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, workspace_root)

from src.factory.dark_factory_orchestrator import DarkFactoryOrchestrator

def main():
    print("Testing Phase 4: External Vision Bridge")
        
    orchestrator = DarkFactoryOrchestrator()
    try:
        result_str = orchestrator.call_mcp_tool(
            "visual_layout_debugger", 
            {"image_path": "/dummy/screenshot.png"}
        )
        print("Success! Result returned:", result_str)
        result = json.loads(result_str)
        
        analysis = result.get("analysis", "")
        if "Geometric Analysis: Element 'Button' found" in analysis:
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
