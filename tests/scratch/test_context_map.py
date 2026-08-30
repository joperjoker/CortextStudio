import time
import os
import sys

workspace_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, workspace_root)

from src.tools.generate_context_map import generate_compact_map

def main():
    target_dir = os.path.join(workspace_root, "src", "mock_heavy")
    start = time.time()
    result = generate_compact_map(target_dir)
    end = time.time()
    elapsed = end - start
    
    print(f"Elapsed time: {elapsed:.2f} seconds")
    print(f"Output length: {len(result)} characters")
    
    if elapsed > 5:
        print("FAILED: Took longer than 5 seconds")
        sys.exit(1)
    
    # Check if length exceeds reasonable token limit approximation (e.g. 50,000 characters)
    if len(result) > 50000:
        print("FAILED: Output too long")
        sys.exit(1)
        
    print("SUCCESS")
    sys.exit(0)

if __name__ == "__main__":
    main()
