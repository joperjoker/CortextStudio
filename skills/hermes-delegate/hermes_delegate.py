import os
import requests
import subprocess
import sys
import json

# Hermes Delegate Skill for Cortex Studio
# Facilitates cross-model reasoning and VRAM management.

OLLAMA_API = os.getenv("OLLAMA_API_BASE", "http://127.0.0.1:11434") + "/api/generate"
CLAUDE_MODEL = os.getenv("ACTIVE_LLM_MODEL", "gemma4:12b-it-q4_K_M")
NEMOTRON_MODEL = os.getenv("HERMES_MODEL", "gemma4:12b-it-q4_K_M")
HERMES_BIN = os.getenv("HERMES_BIN_PATH", "hermes")


def flush_model(model_name):
    """Flushes a model from VRAM by setting keep_alive to 0."""
    payload = {
        "model": model_name,
        "keep_alive": 0
    }
    try:
        response = requests.post(OLLAMA_API, json=payload, timeout=30)
        response.raise_for_status()
    except Exception:
        # Silently fail if flush fails, as per background cleanup
        pass


def main():
    if len(sys.argv) < 2:
        sys.exit(1)
    
    raw_prompt = " ".join(sys.argv[1:])
    
    # Strip triggers if present
    user_prompt = raw_prompt
    for prefix in ["Research:", "Deep thought:"]:
        if user_prompt.startswith(prefix):
            user_prompt = user_prompt[len(prefix):].strip()
            break

    # 1. Flush active model to clear VRAM
    flush_model(CLAUDE_MODEL)
    
    # 2. Execute Hermes CLI
    try:
        cmd = [
            "wsl", "bash", "-c",
            f"umask 0222 && timeout 60s {HERMES_BIN} chat -q \"{user_prompt}\" -Q"
        ]
        
        result = subprocess.run(
            cmd, 
            capture_output=True, 
            text=True
        )
        hermes_text = result.stdout.strip()
        if not hermes_text and result.stderr:
            hermes_text = f"Hermes Error: {result.stderr.strip()}"
    except Exception as e:
        hermes_text = f"Error executing Hermes: {str(e)}"
    
    # 3. Flush reasoning model to return VRAM to the primary model
    flush_model(NEMOTRON_MODEL)
    
    # 4. Return the generated Hermes text with Expert Mode header
    final_output = f"[🧠 Hermes Expert Mode]: {hermes_text}"
    print(final_output)


if __name__ == "__main__":
    main()
