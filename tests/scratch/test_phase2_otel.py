import sys
import os
import json

workspace_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, workspace_root)

from src.factory.dark_factory_orchestrator import DarkFactoryOrchestrator

def main():
    print("Testing Phase 2: OTel Propagation")
    orchestrator = DarkFactoryOrchestrator()
    try:
        # Dry-run call
        result_str = orchestrator.call_mcp_tool(
            "verify_schema", 
            {"ticket_data": {"test": "data"}}
        )
        print("Success! Result returned:", result_str)
        sys.exit(0)
    except Exception as e:
        print(f"Failed: {e}")
        sys.exit(1)
    finally:
        if hasattr(orchestrator, "mcp_process") and orchestrator.mcp_process:
            orchestrator.mcp_process.terminate()

if __name__ == "__main__":
    main()
