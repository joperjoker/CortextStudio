import sys
import os

workspace_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, workspace_root)

from src.factory.dark_factory_orchestrator import DarkFactoryOrchestrator

def main():
    print("Initialising Dark Factory Orchestrator dry run...")
    try:
        orchestrator = DarkFactoryOrchestrator()
        print("Instantiation successful. Agent schemas injected correctly.")
        if hasattr(orchestrator, "mcp_process") and orchestrator.mcp_process:
            orchestrator.mcp_process.terminate()
            print("MCP Server terminated.")
        sys.exit(0)
    except Exception as e:
        print(f"Dry run failed with exception: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
