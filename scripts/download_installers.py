#!/usr/bin/env python3
"""
Prerequisite Installer Downloader for Cortex Studio
Downloads and provisions official installer executables for:
1. Ollama (Local LLM Engine)
2. Docker Desktop (SeekDB & Container Sandbox)
3. Hermes Agent (Nous Research Autonomous Reasoning Framework)
"""

import sys
import os
import platform
import subprocess
import urllib.request
from pathlib import Path

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent
INSTALLERS_DIR = WORKSPACE_ROOT / "installers"

OLLAMA_WIN_URL = "https://ollama.com/download/OllamaSetup.exe"
DOCKER_WIN_URL = "https://desktop.docker.com/win/main/amd64/Docker%20Desktop%20Installer.exe"


def download_file(url: str, output_path: Path):
    """Downloads a file with basic progress display."""
    print(f"--> Downloading from: {url}")
    print(f"--> Target destination: {output_path}")
    INSTALLERS_DIR.mkdir(exist_ok=True)
    
    try:
        def _reporthook(blocknum, blocksize, totalsize):
            readsofar = blocknum * blocksize
            if totalsize > 0:
                percent = readsofar * 100 / totalsize
                s = f"\rProgress: {percent:5.1f}% [{readsofar / (1024*1024):.1f} MB / {totalsize / (1024*1024):.1f} MB]"
                sys.stdout.write(s)
                sys.stdout.flush()
            else:
                sys.stdout.write(f"\rDownloaded {readsofar / (1024*1024):.1f} MB...")
                sys.stdout.flush()

        urllib.request.urlretrieve(url, output_path, _reporthook)
        print("\n[OK] Download completed successfully.")
        return True
    except Exception as e:
        print(f"\n[ERROR] Download failed: {e}")
        return False


def install_ollama(auto_run: bool = True):
    system = platform.system()
    print("==============================================================================")
    print("  OLLAMA LOCAL LLM ENGINE - INSTALLER PROVISIONER")
    print("==============================================================================")
    
    if system == "Windows":
        target = INSTALLERS_DIR / "OllamaSetup.exe"
        if not target.exists():
            success = download_file(OLLAMA_WIN_URL, target)
            if not success:
                return False
        else:
            print(f"[OK] Found existing installer at {target}")
            
        if auto_run:
            print(f"--> Launching Ollama Windows Installer ({target})...")
            try:
                subprocess.Popen([str(target)], shell=True)
                print("[OK] Ollama installer started.")
            except Exception as e:
                print(f"[ERROR] Could not launch installer: {e}")
    else:
        print("On Linux/macOS, running official install script:")
        print("curl -fsSL https://ollama.com/install.sh | sh")
        if auto_run:
            subprocess.run("curl -fsSL https://ollama.com/install.sh | sh", shell=True)


def install_docker(auto_run: bool = True):
    system = platform.system()
    print("==============================================================================")
    print("  DOCKER DESKTOP - INSTALLER PROVISIONER")
    print("==============================================================================")
    
    if system == "Windows":
        target = INSTALLERS_DIR / "DockerDesktopInstaller.exe"
        if not target.exists():
            success = download_file(DOCKER_WIN_URL, target)
            if not success:
                return False
        else:
            print(f"[OK] Found existing installer at {target}")
            
        if auto_run:
            print(f"--> Launching Docker Desktop Installer ({target})...")
            try:
                subprocess.Popen([str(target)], shell=True)
                print("[OK] Docker Desktop installer started.")
            except Exception as e:
                print(f"[ERROR] Could not launch installer: {e}")
    else:
        print("Please follow official Docker Desktop/Engine instructions for your Linux/macOS distro:")
        print("https://docs.docker.com/engine/install/")


def install_hermes(auto_run: bool = True):
    system = platform.system()
    print("==============================================================================")
    print("  HERMES AGENT FRAMEWORK - INSTALLER PROVISIONER")
    print("==============================================================================")
    
    script_path = WORKSPACE_ROOT / "scripts" / "install_hermes_wsl.sh"
    
    if system == "Windows":
        print("Provisioning Hermes Agent inside WSL2 environment...")
        if auto_run:
            try:
                cmd = f"wsl bash \"{script_path.as_posix()}\""
                res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
                print(res.stdout)
                if res.returncode == 0:
                    print("[OK] Hermes Agent successfully installed in WSL2.")
                else:
                    print(f"[INFO] WSL output: {res.stderr}")
                    print("Alternatively, run in WSL: curl -fsSL https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.sh | bash")
            except Exception as e:
                print(f"[ERROR] Could not invoke WSL installer: {e}")
    else:
        print("Installing Hermes Agent framework...")
        if auto_run:
            cmd = "curl -fsSL https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.sh | bash"
            subprocess.run(cmd, shell=True)


if __name__ == "__main__":
    args = [a.lower() for a in sys.argv[1:]]
    run_now = "--no-run" not in args
    
    if "--ollama" in args:
        install_ollama(auto_run=run_now)
    elif "--docker" in args:
        install_docker(auto_run=run_now)
    elif "--hermes" in args:
        install_hermes(auto_run=run_now)
    elif "--all" in args:
        install_ollama(auto_run=run_now)
        install_docker(auto_run=run_now)
        install_hermes(auto_run=run_now)
    else:
        print("Usage: python scripts/download_installers.py [--ollama] [--docker] [--hermes] [--all] [--no-run]")
        print("\nDefaulting to downloading Ollama installer...")
        install_ollama(auto_run=run_now)
