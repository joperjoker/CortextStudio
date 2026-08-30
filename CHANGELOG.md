# Changelog

All notable changes to **Cortex Studio** ([joperjoker/CortextStudio](https://github.com/joperjoker/CortextStudio)) will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.4.0] - 2026-08-30

### Added
- Official **Cortex Studio** re-branding and unified self-service installer pipeline (`setup.bat`, `setup.sh`).
- Automated prerequisite downloader (`scripts/download_installers.py`) for Ollama and Docker Desktop.
- 1-Click service triggers and model pullers in Web Dashboard settings GUI (`/api/services/start`).
- Multi-channel content publishing matrix for Substack, Twitter/X, LinkedIn, and Markdown blogs.
- 7 specialist subagents (`supervisor`, `planner`, `context_architect`, `coder_backend`, `coder_frontend`, `validator_qa`, `publisher_ops`) governed by strict 4,000-token context budget clamping.

### Changed
- Migrated default repository remote to `https://github.com/joperjoker/CortextStudio.git`.
- Synchronized AST Knowledge Graph topology with 264 nodes and 270 edges.
- Automated evaluation flywheel benchmark suite passing 31/31 gold test cases (100.0% pass rate).
