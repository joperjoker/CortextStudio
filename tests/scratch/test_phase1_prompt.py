import os
import sys

workspace_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, workspace_root)

from src.factory.prompt_compiler import PromptCompiler

def test_compiler():
    compiler = PromptCompiler()
    raw_ticket = "Please refactor the authentication component."
    target_dir = os.path.join(workspace_root, "src", "zazalaser")
    
    compiled = compiler.compile_ticket(raw_ticket, target_dir)
    
    assert "<context>" in compiled, "Missing Extensible Markup Language context tag."
    assert "<instruction>" in compiled, "Missing Extensible Markup Language instruction tag."
    assert "You must strictly utilise British English spelling conventions." in compiled, "Missing system directives."
    assert compiled.endswith("</instruction>"), "Instruction tag is not at the end."
    assert "Please refactor the authentication component." in compiled, "Missing core objective."
    
    print("Phase 1 Verification: Success")
    sys.exit(0)

if __name__ == "__main__":
    test_compiler()
