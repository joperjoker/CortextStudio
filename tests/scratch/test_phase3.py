import sys
import os
import json

workspace_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, workspace_root)

from src.factory.dark_factory_orchestrator import DarkFactoryOrchestrator

def main():
    print("Testing Phase 3: Hardware Resource Allocator")
        
    orchestrator = DarkFactoryOrchestrator()
    try:
        result_str = orchestrator.call_mcp_tool(
            "manage_inference_resources", 
            {"task_payload": "Complex Logic Required"}
        )
        print("Success! Result returned:", result_str)
        result = json.loads(result_str)
        
        # Verify order
        logs = result.get("log", [])
        if len(logs) == 3 and "flush" in logs[0] and "Windows Subsystem for Linux 2" in logs[1] and "Reloading" in logs[2]:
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
