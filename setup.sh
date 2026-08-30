#!/bin/bash
set -e

echo "=============================================================================="
echo "  CORTEX STUDIO - HASSLE-FREE 1-CLICK AUTOMATED INSTALLER"
echo "=============================================================================="

# 1. Check Python installation
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python 3.10+ is required but not installed."
    echo "Please install Python 3.10+ and ensure python3 is in your PATH."
    exit 1
fi

echo "[1/7] Python installation detected: $(python3 --version)"

# 2. Create virtual environment if missing
if [ ! -d ".venv" ]; then
    echo "[2/7] Creating virtual environment (.venv)..."
    python3 -m venv .venv
else
    echo "[2/7] Virtual environment (.venv) already exists."
fi

# 3. Activate and Install dependencies
echo "[3/7] Installing core dependencies..."
source .venv/bin/activate
pip install --upgrade pip --quiet
pip install -r requirements.txt --quiet

# 4. Auto-Provision Ollama Local LLM Engine
echo "[4/7] Auto-checking Ollama Engine..."
if command -v ollama &> /dev/null; then
    echo "      [OK] Ollama binary is installed."
else
    echo "      [AUTO-INSTALL] Installing Ollama Engine..."
    curl -fsSL https://ollama.com/install.sh | sh || true
fi

# 5. Auto-Provision Docker Engine
echo "[5/7] Auto-checking Docker Engine..."
if command -v docker &> /dev/null; then
    echo "      [OK] Docker engine is installed."
else
    echo "      [INFO] Docker not detected. Embedded zero-config vector memory active."
fi

# 6. Auto-Provision Hermes Agent Framework
echo "[6/7] Auto-checking Hermes Agent Framework..."
if command -v hermes &> /dev/null || [ -f "$HOME/.local/bin/hermes" ]; then
    echo "      [OK] Hermes Agent framework detected."
else
    echo "      [AUTO-INSTALL] Installing Hermes Agent framework..."
    curl -fsSL https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.sh | bash || true
fi

# 7. Setup Configuration File
if [ ! -f ".env" ]; then
    echo "[7/7] Initializing default .env configuration..."
    cp .env.example .env
    echo "      [OK] Created default .env configuration."
else
    echo "[7/7] Configuration file .env is ready."
fi

# Run Verification Benchmarks
echo ""
echo "Running automatic system verification flywheel..."
if [ -f "tests/evals/run_evals.py" ]; then
    python3 tests/evals/run_evals.py
fi

echo ""
echo "=============================================================================="
echo "  🎉 HASSLE-FREE INSTALLATION & PROVISIONING COMPLETE!"
echo "  To launch the Web Command Center & Configuration Dashboard:"
echo "     1. Run: ./start_dashboard.sh"
echo "     2. Open Browser: http://127.0.0.1:8000"
echo "=============================================================================="
