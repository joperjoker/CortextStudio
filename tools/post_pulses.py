import os
import sys
import json
import time

workspace_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, workspace_root)

from src.factory.dark_factory_orchestrator import DarkFactoryOrchestrator

def publish_with_retry(orchestrator, platform, pulse_path, max_delay=300):
    print(f"\n[Publishing] {platform.capitalize()} Post from: {pulse_path}")
    attempt = 1
    delay = 10
    
    while True:
        print(f"[{platform.capitalize()}] Attempt {attempt}...")
        try:
            res = orchestrator.call_mcp_tool(f"publish_to_{platform}", {"pulse_path": pulse_path})
            res_str = str(res)
            print(f"[{platform.capitalize()}] Response: {res_str}")
            
            if "Successfully published" in res_str or "Success" in res_str:
                print(f"[{platform.capitalize()}] Publish confirmed.")
                break
            else:
                print(f"[{platform.capitalize()}] Publish failed or inconclusive. Retrying in {delay} seconds...")
        except Exception as e:
            print(f"[{platform.capitalize()}] Error during publish: {e}")
            
        time.sleep(delay)
        delay = min(delay * 2, max_delay)
        attempt += 1

def publish_content():
    print("Initiating DaddyLearns UI-Driven Publishing Pipeline with Resilience Loop...")
    
    queue_path = os.path.join(workspace_root, "temp_empty_queue.json")
    with open(queue_path, "w", encoding="utf-8") as f:
        json.dump({"execution_mode": "Execute", "queue": []}, f)
        
    orchestrator = DarkFactoryOrchestrator(queue_path=queue_path)
    
    # Wait for MCP server to start up
    time.sleep(2)
    
    latest_ig_path = os.path.join(workspace_root, "pulses", "LATEST_IG")
    latest_substack_path = os.path.join(workspace_root, "pulses", "LATEST_IG")
    
    publish_with_retry(orchestrator, "instagram", latest_ig_path)
    
    # Uncomment the following when Substack is ready to be resiliently posted
    # publish_with_retry(orchestrator, "substack", latest_substack_path)
    
    orchestrator.mcp_process.kill()
    if os.path.exists(queue_path):
        os.remove(queue_path)

if __name__ == "__main__":
    publish_content()
