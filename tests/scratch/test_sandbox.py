import sys
import os

workspace_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, workspace_root)

from src.factory.validation_gates import verify_sandbox

def main():
    malicious_file = os.path.join(workspace_root, "scratch", "malicious.py")
    print("Testing malicious file with verify_sandbox...")
    result = verify_sandbox(malicious_file)
    print("--- Result ---")
    print(result)
    print("--- End Result ---")
    
    if result is None:
        print("FAILED: Sandbox should have returned an error string, but returned None")
        sys.exit(1)
        
    if "Read-only file system" in result or "Read-only" in result or "Write failed" in result or "Permission denied" in result or "MemoryError" in result or "TimeoutExpired" in result or "Killed" in result or "timeout" in result.lower() or "read-only" in result.lower():
        print("SUCCESS")
        sys.exit(0)
    else:
        print("FAILED: Did not find expected timeout or read-only failure.")
        sys.exit(1)

if __name__ == "__main__":
    main()
