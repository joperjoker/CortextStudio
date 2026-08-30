import os
import sys

workspace_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, workspace_root)

from src.factory.prompt_compiler import PromptCompiler

def test_routing():
    compiler = PromptCompiler()
    
    simple_ticket = "Fix a typo in the documentation."
    complex_ticket = "Refactor the database architecture to support complex queries."
    
    target_dir = os.path.join(workspace_root, "src", "zazalaser")
    
    _, effort_simple = compiler.compile_ticket(simple_ticket, target_dir)
    _, effort_complex = compiler.compile_ticket(complex_ticket, target_dir)
    
    assert effort_simple == "low", f"Expected low, got {effort_simple}"
    assert effort_complex == "high", f"Expected high, got {effort_complex}"
    
    print("Phase 2 Verification: Success")
    sys.exit(0)

if __name__ == "__main__":
    test_routing()
