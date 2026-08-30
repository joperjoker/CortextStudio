#!/bin/bash
set -e

echo "=============================================================================="
echo "  CORTEX STUDIO - PERSONAL SECOND BRAIN & AGENT WORKBENCH"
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

# 4. Check Ollama & Local Models
echo "[4/7] Inspecting Local LLM & Ollama Engine..."
if command -v ollama &> /dev/null; then
    echo "      [OK] Ollama binary is installed."
    ollama list 2>/dev/null || echo "      (Ollama background service is offline; start it anytime via Dashboard)"
else
    echo "      [INFO] Ollama not found in PATH."
    echo "      You can install Ollama (curl -fsSL https://ollama.com/install.sh | sh)"
    echo "      or configure Cloud APIs (Anthropic, OpenAI, Gemini) via Dashboard GUI."
fi

# 5. Check SeekDB & Vector Database
echo "[5/7] Inspecting Vector Database & Memory Layer..."
if command -v docker &> /dev/null; then
    echo "      [OK] Docker detected. SeekDB container supported."
else
    echo "      [INFO] Docker not detected. Zero-config Embedded Vector Memory Active"
    echo "      (Transactional memory located in memory/factory_vectors.json)."
fi

# 6. Setup Configuration File
if [ ! -f ".env" ]; then
    echo "[6/7] Initializing default .env configuration..."
    cp .env.example .env
    echo "      [OK] Created .env template. You can configure API keys in the Web Dashboard."
else
    echo "[6/7] Configuration file .env is ready."
fi

# 7. Synchronize Hermes Agent Framework
echo "[7/7] Synchronizing Hermes Agent Ecosystem (Profiles, Skills, AST Graph & Gateway)..."
python3 src/core/engine/sync_engine.py

# Run Verification Benchmarks
echo ""
echo "Running verification benchmark flywheel..."
python3 tests/evals/run_evals.py

echo ""
echo "=============================================================================="
echo "  INSTALLATION & PROVISIONING COMPLETE!"
echo "  To launch the Web Command Center & Configuration GUI:"
echo "     source .venv/bin/activate"
echo "     python3 src/dashboard/launcher.py"
echo "     Open: http://127.0.0.1:8000"
echo "=============================================================================="
