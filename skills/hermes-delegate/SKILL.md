---
name: hermes-delegate
description: "Delegates complex research and deep reasoning tasks to the Hermes Agent framework running in WSL2. Automatically manages VRAM by flushing models before and after execution."
metadata: {"openclaw":{"emoji":"🧠","requires":{"bins":["wsl","python3"],"env":[]}}}
---

# Hermes Delegate Skill

The Hermes Delegate skill allows Meddy to hand off high-compute reasoning tasks to the **Hermes Agent** framework running inside WSL2. 

## Triggers

This skill is intended to be invoked when the following patterns are detected:
- `Research: <query>`
- `Deep thought: <query>`

## Features

- **Automated VRAM Management**: Flushes `openclaw-claude:latest` to clear space for `nemotron-3-nano:4b`, then flushes Nemotron once finished to restore responsiveness to the main agent.
- **WSL2 Integration**: Bridges the gap between Windows-hosted OpenClaw and Linux-hosted Hermes.
- **Zero-Persistence Inference**: Ensures models do not stay loaded in VRAM unnecessarily (`keep_alive: 0`).

## Installation Requirements

1. **WSL2**: Ubuntu or similar distribution with Hermes installed.
2. **Hermes**: Installed via the official installer in `~/hermes-lab`.
3. **Ollama**: Configured on Windows with `OLLAMA_HOST="0.0.0.0"` and models pulled.

## Troubleshooting

- **Connection Error**: Ensure Windows Ollama has been restarted after setting the `OLLAMA_HOST` environment variable.
- **Command Not Found**: Ensure `hermes` is in the WSL user's PATH or check `~/.local/bin/hermes`.
