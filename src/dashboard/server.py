import os
import json
import asyncio
import subprocess
from pathlib import Path
from typing import Dict, Any, List

from fastapi import FastAPI, HTTPException, BackgroundTask
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel
import dotenv

app = FastAPI(title="Cortex Studio API", version="2.4.0")

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent.parent
STATIC_DIR = Path(__file__).resolve().parent / "static"
ENV_FILE = WORKSPACE_ROOT / ".env"

app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


class ServiceAction(BaseModel):
    service: str
    action: str = "start"


class SettingsPayload(BaseModel):
    env_vars: Dict[str, str]


@app.get("/", response_class=HTMLResponse)
async def get_dashboard():
    index_file = STATIC_DIR / "index.html"
    if not index_file.exists():
        raise HTTPException(status_code=404, detail="Dashboard UI not found.")
    return HTMLResponse(content=index_file.read_text(encoding="utf-8"))


@app.get("/api/health")
async def health_check():
    return {
        "status": "online",
        "app_name": "Cortex Studio",
        "version": "2.4.0",
        "workspace": str(WORKSPACE_ROOT),
    }


@app.get("/api/config/env")
async def get_env_config():
    if not ENV_FILE.exists():
        example = WORKSPACE_ROOT / ".env.example"
        if example.exists():
            ENV_FILE.write_text(example.read_text(encoding="utf-8"), encoding="utf-8")
        else:
            ENV_FILE.write_text("", encoding="utf-8")

    env_data = dotenv.dotenv_values(str(ENV_FILE))
    return {"status": "ok", "env": env_data}


@app.post("/api/config/env")
async def save_env_config(payload: SettingsPayload):
    try:
        content = []
        for k, v in payload.env_vars.items():
            content.append(f"{k}={v}")
        ENV_FILE.write_text("\n".join(content), encoding="utf-8")
        return {"status": "ok", "message": "Configuration saved to .env"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/services/start")
async def manage_services(action: ServiceAction):
    srv = action.service.lower()
    
    if srv == "install_ollama":
        python_bin = WORKSPACE_ROOT / ".venv" / "Scripts" / "python.exe"
        if not python_bin.exists():
            python_bin = "python"
        cmd = f'"{python_bin}" scripts/download_installers.py --ollama'
        subprocess.Popen(cmd, shell=True, cwd=str(WORKSPACE_ROOT))
        return {"status": "ok", "message": "Ollama installer initiated."}

    elif srv == "install_docker":
        python_bin = WORKSPACE_ROOT / ".venv" / "Scripts" / "python.exe"
        if not python_bin.exists():
            python_bin = "python"
        cmd = f'"{python_bin}" scripts/download_installers.py --docker'
        subprocess.Popen(cmd, shell=True, cwd=str(WORKSPACE_ROOT))
        return {"status": "ok", "message": "Docker Desktop installer initiated."}

    elif srv == "install_hermes":
        python_bin = WORKSPACE_ROOT / ".venv" / "Scripts" / "python.exe"
        if not python_bin.exists():
            python_bin = "python"
        cmd = f'"{python_bin}" scripts/download_installers.py --hermes'
        subprocess.Popen(cmd, shell=True, cwd=str(WORKSPACE_ROOT))
        return {"status": "ok", "message": "Hermes Agent installer initiated."}

    return {"status": "ok", "message": f"Service {srv} action {action.action} triggered."}
