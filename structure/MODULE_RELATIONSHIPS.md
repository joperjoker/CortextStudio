# Project Module Relationships & Interaction Lifecycles

This document details the functional contracts, component interfaces, data flow lifecycles, and subagent swarm protocols connecting all subsystems in `my-personal-agent` (**Antigravity AI OS / RGOGC Meta-Orchestrator**).

---

## 1. Subsystem Layer Functional Contracts

### A. Swarm & Core Engine Layer (`src/core/engine/`, `src/core/routing/`)
- **`src/core/engine/worktree_swarm_manager.py`**:
  - *Responsibility*: Provisions and cleans up isolated Git worktrees under `.worktrees/swarm_<agent_id>` for parallel subagent execution.
  - *Contract*: Guarantees zero file-lock collisions and branch isolation during multi-agent refactoring.
  - *Dependencies*: Interacts with Git CLI, `.claude/config.json`, and `src/core/engine/harness.py`.
- **`src/core/engine/harness.py`**:
  - *Responsibility*: RGOGC Phase 0 Pre-Execution Gating harness.
  - *Contract*: Enforces strict Phase 0 sequence: Intent Analysis $	o$ AST Dependency Querying $	o$ RGOGC DAG Synthesis $	o$ Intelligent Subagent Routing $	o$ Deterministic Test Gate.
  - *Dependencies*: Imports `src/core/routing/execution_guardrail.py`, `src/core/routing/hybrid_graph_retriever.py`, and `src/core/utils/grounding_validator.py`.
- **`src/core/routing/hybrid_graph_retriever.py`**:
  - *Responsibility*: RAG retrieval engine combining BM25 lexical search, 1-hop/2-hop AST graph dependencies from `.understand-anything/knowledge-graph.json`, and SeekDB vectors using Reciprocal Rank Fusion (RRF).
  - *Contract*: Returns Virtual Context Paging slices constrained to $\le 4000$ tokens (16,000 chars).
- **`src/core/routing/quarantine_sanitizer.py`**:
  - *Responsibility*: Ingestion safety gate protecting against prompt injection and delimiter spoofing in untrusted raw inputs.

---

### B. Dark Factory & Automated Publishing Layer (`src/factory/`, `src/core/pulse/`, `src/core/services/`)
- **`src/factory/dark_factory_orchestrator.py`**:
  - *Responsibility*: Headless worker process polling `src/factory/factory_queue.json` for pending publication tickets.
  - *Contract*: Triggers FastMCP JSON-RPC tools and updates ticket state to `Completed` or `Processed (Sandbox)`.
- **`src/factory/mcp_server.py`**:
  - *Responsibility*: MCP FastMCP server exposing tools (`publish_pulse`, `query_memory`, `check_factory_status`).
  - *Dependencies*: Invokes `src/core/services/publish_service.py` for Playwright-driven Substack and REST Instagram API publishing.
- **`src/core/pulse/daddylearns_pulse.py`**:
  - *Responsibility*: DaddyLearns 20-pillar educational engine generating Substack essays, Instagram carousels, and FLUX.1 ComfyUI image prompts.
  - *Contract*: Enforces 50-entry rolling deduplication in `src/core/pulse/deduplication_log.json` and stages output to `pulses/<timestamp>_<topic>/`.

---

### C. Command Center Web Dashboard (`src/dashboard/`)
- **`src/dashboard/server.py`**:
  - *Responsibility*: FastAPI backend server on Port 8000 providing REST endpoints for live telemetry, Swarm drawer status, Radar pillar analytics, and Wiki editing.
  - *Dependencies*: Serves static assets in `src/dashboard/static/` (index.html, Vanilla CSS design tokens, Chart.js radar, D3.js force graph).
  - *Subsystem Links*: Reads `.claude/config.json`, `knowledge_vault/02_wiki_pages/`, and `.understand-anything/knowledge-graph.json`.

---

### D. Memory & Knowledge Vault Ingestion (`src/memory/`, `knowledge_vault/`)
- **`src/memory/ingestion/ingest.py`**:
  - *Responsibility*: 14-Agent Cognitive Map-Reduce pipeline.
  - *Lifecycle*: Reads raw inputs from `knowledge_vault/01_raw_inputs/` $	o$ sanitizes via `QuarantineSanitizer` $	o$ synthesizes Open Knowledge Format wiki articles in `knowledge_vault/02_wiki_pages/` $	o$ updates `memory/factory_vectors.json`.
- **`src/memory/wiki_maintainer.py`**:
  - *Responsibility*: Automated wiki linter ensuring bidirectional `[[wikilinks]]` across all 68 wiki articles remain unbroken.

---

### E. Test & Evaluation Flywheel Layer (`tests/`)
- **`tests/evals/run_evals.py`**:
  - *Responsibility*: Automated benchmark runner processing 31 golden test cases in `tests/evals/golden_dataset.jsonl` testing intent classification, security guardrails, schema compliance, and swarm routing.
- **`tests/synthetic_fixtures.py`**:
  - *Responsibility*: Air-gapped synthetic test isolation harness providing mock responses for OceanBase SeekDB, Ollama, ComfyUI, ClickHouse, and Langfuse. Guaranteed execution without live network daemons.

---

## 2. End-to-End System Execution Lifecycles

```
+-----------------------------------------------------------------------------------+
|                              1. INGESTION LIFECYCLE                               |
| Raw Input Note (.md/.wav) -> knowledge_vault/01_raw_inputs/                      |
|   -> QuarantineSanitizer.sanitize_input()                                         |
|   -> src/memory/ingestion/ingest.py (14-agent Map-Reduce)                         |
|   -> knowledge_vault/02_wiki_pages/ (68 Open Knowledge Format articles)          |
|   -> python src/core/tools/build_knowledge_graph.py                               |
|   -> .understand-anything/knowledge-graph.json (AST Graph)                       |
+-----------------------------------------------------------------------------------+

+-----------------------------------------------------------------------------------+
|                     2. DARK FACTORY CONTENT & PUBLISHING LIFECYCLE                 |
| daddylearns_pulse.py -> reads wiki pillars -> deduplication_log.json check        |
|   -> renders Substack essay & carousels -> staged in pulses/<timestamp>/          |
|   -> enqueues ticket to src/factory/factory_queue.json                           |
|   -> dark_factory_orchestrator.py -> mcp_server.py -> publish_service.py          |
|   -> Substack / Instagram API / .github/workflows/social_media_publisher.yml      |
+-----------------------------------------------------------------------------------+

+-----------------------------------------------------------------------------------+
|                        3. RGOGC SWARM EXECUTION LIFECYCLE                        |
| User Intent -> Phase 0 Harness -> AST Graph Query -> RGOGC DAG Synthesis          |
|   -> WorktreeSwarmManager.provision_worktree() (.worktrees/swarm_<agent_id>)      |
|   -> Specialist Subagent (.claude/agents/*.md) -> code edit                       |
|   -> Deterministic Test Gate (python tests/evals/run_evals.py & unittests)        |
|   -> Fast-forward git merge & worktree cleanup                                    |
+-----------------------------------------------------------------------------------+
```
