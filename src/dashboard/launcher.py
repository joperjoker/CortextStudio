#!/usr/bin/env python3
"""
Dashboard Launcher for Cortex Studio
Launches uvicorn ASGI web server on http://127.0.0.1:8000
"""

import sys
import uvicorn
from pathlib import Path

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WORKSPACE_ROOT))

def main():
    print("=" * 80)
    print("  CORTEX STUDIO - WEB COMMAND CENTER & AGENT WORKBENCH")
    print("  Host: http://127.0.0.1:8000")
    print("=" * 80)
    uvicorn.run("src.dashboard.server:app", host="127.0.0.1", port=8000, reload=True)

if __name__ == "__main__":
    main()
