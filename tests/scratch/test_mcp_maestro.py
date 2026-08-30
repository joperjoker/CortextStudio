import sys
import os

workspace_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, workspace_root)

from src.factory.dark_factory_orchestrator import DarkFactoryOrchestrator

def main():
    print("Testing Maestro RPC...")
    orchestrator = DarkFactoryOrchestrator()
    try:
        result = orchestrator.call_mcp_tool(
            "execute_visual_test", 
            {"apk_path": "/dummy/path/app.apk", "maestro_script": "appId: com.example\n---\n- launchApp"}
        )
        print("Success! Result returned:", type(result))
        sys.exit(0)
    except Exception as e:
        print(f"Failed: {e}")
        sys.exit(1)
    finally:
        if hasattr(orchestrator, "mcp_process") and orchestrator.mcp_process:
            orchestrator.mcp_process.terminate()

if __name__ == "__main__":
    main()
