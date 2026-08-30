import subprocess
import sys
import json

def run_python_repl(code_str):
    """Executes Python code dynamically and returns the stdout."""
    try:
        result = subprocess.run(
            [sys.executable, "-c", code_str],
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout
    except subprocess.CalledProcessError as e:
        return f"Error executing Python: {e.stderr}"

def run_bash_primitive(command_str):
    """Executes a bash/PowerShell command and returns the stdout."""
    try:
        result = subprocess.run(
            command_str,
            shell=True,
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout
    except subprocess.CalledProcessError as e:
        return f"Error executing Command: {e.stderr}"

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python repl_primitive.py [python|bash] \"<code_or_command>\"")
        sys.exit(1)
        
    mode = sys.argv[1]
    payload = sys.argv[2]
    
    if mode == "python":
        print(run_python_repl(payload))
    elif mode == "bash":
        print(run_bash_primitive(payload))
    else:
        print(f"Unknown mode: {mode}")
