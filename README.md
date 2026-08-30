# Cortex Studio 🧠⚡
> **Personal Second Brain & Multi-Agent Workbench**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python: 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![FastAPI: 0.110+](https://img.shields.io/badge/FastAPI-0.110%2B-009688.svg)](https://fastapi.tiangolo.com/)
[![Ecosystem: Local AI](https://img.shields.io/badge/Ecosystem-Ollama%20%7C%20SeekDB%20%7C%20FastMCP-purple.svg)](https://github.com/joperjoker/CortextStudio)

Welcome to **Cortex Studio** ([joperjoker/CortextStudio](https://github.com/joperjoker/CortextStudio)), a personal, open-source AI workstation that connects your notes, research, and Second Brain knowledge vault with autonomous multi-agent swarms.

Cortex Studio combines **local-first privacy**, **Karpathy-style context density**, and **autonomous execution guardrails** in a unified Web Command Center.

---

## 🏛️ System Architecture & Subsystems

Cortex Studio is engineered around five interconnected cognitive layers:

```mermaid
graph TD
    User([👤 User / Operator]) --> Dashboard[🖥️ Web Command Center GUI - Port 8000]
    
    subgraph Swarm ["🤖 Specialist Subagent Swarm Fleet"]
        Supervisor[🎯 Supervisor]
        Planner[📋 Planner]
        ContextArch[🔍 Context Architect]
        CoderBE[💻 Coder Backend]
        CoderFE[🎨 Coder Frontend]
        ValidatorQA[🛡️ Validator QA]
        PublisherOps[📢 Publisher Ops]
    end
    
    subgraph Brain ["🧠 Second Brain & Memory Layer"]
        Wiki[📚 Open Knowledge Vault - 68 Wiki Pages]
        ASTGraph[🌐 AST Knowledge Graph - 264 Nodes]
        HybridRAG[⚡ Hybrid RAG - BM25 + SeekDB Vector Fusion]
    end

    subgraph Factory ["⚡ Dark Factory Publishing Pipeline"]
        Scout[🔎 Tech Scout Scraper]
        Pulse[✍️ 20-Pillar Pulse Engine]
        Matrix[📢 Multi-Channel Formatter: Substack / Twitter / LinkedIn / Blog]
    end

    subgraph Safety ["🔒 Execution & Security Guardrails"]
        Quarantine[🛡️ Quarantine Sanitizer & Injection Shield]
        Grounding[📝 Grounding Validator & Footnote Verifier]
        Sandbox[📦 Git Worktree Sandboxes - 4,000 Token Budget]
    end

    Dashboard <--> Supervisor
    Supervisor <--> Planner
    Planner --> ContextArch
    ContextArch <--> HybridRAG
    ContextArch <--> ASTGraph
    Supervisor --> CoderBE & CoderFE
    CoderBE & CoderFE --> Sandbox
    Sandbox --> ValidatorQA
    Supervisor --> Scout & Pulse
    Pulse --> Grounding
    Grounding --> Matrix
```

### 1. 🤖 Specialist Subagent Swarm Fleet
A team of 7 specialized Claude agents isolated in sandboxed Git worktrees (`.worktrees/swarm_<agent_id>`). Each dispatch enforces strict **Karpathy 4,000-token context clamping** ($16,000$ characters) to eliminate hallucination and preserve high reasoning density:
* **`supervisor`**: High-level intent router and swarm manager.
* **`planner`**: Intent analyzer and Directed Acyclic Graph (DAG) task architect.
* **`context_architect`**: Context bounder, virtual context pager, and RAG retriever.
* **`coder_backend`**: Server, FastAPI, sqlite, and MCP database developer.
* **`coder_frontend`**: HTML5, Vanilla CSS, and JavaScript interactive component developer.
* **`validator_qa`**: Quality assurance, unit test executor, and zero-regression gate.
* **`publisher_ops`**: Dark Factory publisher and multi-channel content operator.

### 2. 🧠 Second Brain & Hybrid RAG Retrieval
* **Open Knowledge Format Wiki**: 68 curated articles in `knowledge_vault/02_wiki_pages/` connected via bidirectional `[[wikilinks]]`.
* **AST Knowledge Graph**: Abstract Syntax Tree graph parser (`src/core/tools/build_knowledge_graph.py`) maintaining 264 nodes and 270 edges in `.understand-anything/knowledge-graph.json`.
* **Hybrid Graph Fusion**: Reciprocal Rank Fusion (RRF) combining Lexical BM25, 2-hop AST dependencies, and SeekDB vector embeddings (`memory/factory_vectors.json`).

### 3. ⚡ Dark Factory & Multi-Channel Content Engine
* **20 Pedagogical Pillars**: Configurable domain radar (`knowledge_vault/pillars_config.json`) covering Cognitive Neuroscience, AI Engineering, Modern Pedagogy, and Executive Function.
* **Multi-Channel Formatter**: Compiles raw research into Substack newsletters, Twitter/X 280-character threads, LinkedIn posts, and Markdown blog essays.
* **Rolling Deduplication Filter**: 50-entry rolling log (`src/core/pulse/deduplication_log.json`) preventing repeated topics.

### 4. 🔒 Safety & Execution Guardrails
* **Quarantine Sanitizer**: Sanitizes untrusted incoming inputs (WhatsApp transcripts, external web text) to block prompt injection attacks.
* **Grounding Validator**: Verifies generated assertions against verbatim quotes from the Second Brain to guarantee $\ge 90\%$ faithfulness and inject footnote citations.

---

## 🎨 Web Command Center & UI/UX Design System

Cortex Studio features a standalone FastAPI Web Dashboard at `http://127.0.0.1:8000`:

* **Refero Monochromatic Token Palette**: Pristine dark/light mode UI built with custom CSS tokens (`--color-canvas`, `--color-surface-alt`, `--color-hairline`, `--color-ink`).
* **Modern Typography**: Powered by **Geist** for crisp structural headings and **JetBrains Mono** for code and AST graph nodes.
* **Interactive Views**:
  1. **Overview & 20-Pillar Radar**: Dynamic SVG topology and Chart.js radar tracking knowledge density.
  2. **Agent Matrix & Chat**: Multi-agent ReAct chat with real-time tool execution trace logs.
  3. **Second Brain Studio**: Live markdown wiki editor with atomic disk persistence and node inspector.
  4. **Swarm Fleet**: Provision and monitor isolated Git worktrees.
  5. **Factory Queue**: Ticket pipeline for multi-channel publication dry-runs.
  6. **System Health**: Real-time daemon monitoring (Ollama, SeekDB, ComfyUI, ClickHouse).
  7. **Evaluations**: Benchmark pass rates and test case telemetry.
  8. **Settings GUI**: Visual `.env` editor to configure API keys, local models, and service ports.

---

## 📥 Installation & Setup

### System Requirements
* **OS**: Windows 10/11, macOS, or Linux
* **Python**: 3.10 or higher
* **Optional**: [Ollama](https://ollama.com) (for 100% offline local LLMs) or [Docker Desktop](https://www.docker.com/) (for SeekDB vector containers)

### 1. Clone Repository
```powershell
git clone https://github.com/joperjoker/CortextStudio.git
cd CortextStudio
```

### 2. Run Self-Service Setup

#### Windows (PowerShell / CMD):
```powershell
.\setup.bat
```

#### Linux / macOS:
```bash
chmod +x setup.sh
./setup.sh
```

> 💡 **Automated Prerequisite Installer**:
> If Ollama or Docker Desktop are missing, `setup.bat` will prompt you to automatically download and launch the official installers via `scripts/download_installers.py`.

### 3. Launch the Web Command Center

```powershell
# Windows
.\start_dashboard.bat

# Linux / macOS
./start_dashboard.sh
```

Open **[http://127.0.0.1:8000](http://127.0.0.1:8000)** in your browser.

---

## ⚙️ Configuration & API Settings

Configure all environment settings directly from the **Settings & API Keys** modal in the Web Dashboard, or by copying `.env.example` to `.env`:

```bash
cp .env.example .env
```

### Supported Settings:
| Variable | Description | Default / Example |
| :--- | :--- | :--- |
| `LLM_PROVIDER` | Active LLM inference provider | `ollama`, `anthropic`, `openai`, `gemini`, `openrouter` |
| `LOCAL_LLM_MODEL` | Target local model in Ollama | `gemma4:12b-it-q4_K_M` |
| `OLLAMA_BASE_URL` | Local Ollama service URL | `http://127.0.0.1:11434` |
| `ANTHROPIC_API_KEY` | Anthropic Claude API Key (Cloud) | `sk-ant-api03-...` |
| `OPENAI_API_KEY` | OpenAI API Key (Cloud) | `sk-proj-...` |
| `GEMINI_API_KEY` | Google Gemini API Key (Cloud) | `AIzaSy...` |
| `SUBSTACK_EMAIL` | Substack email for automated publishing | `author@example.com` |

---

## 🧪 Verification Benchmarks & Quality Assurance

Before committing changes, run the deterministic verification loop to guarantee zero system regressions:

```powershell
# 1. Initialize Python Path
$env:PYTHONPATH="."

# 2. Rebuild & Synchronize AST Knowledge Graph
python src/core/tools/build_knowledge_graph.py

# 3. Execute 31-Benchmark Evaluation Flywheel
python tests/evals/run_evals.py

# 4. Run Core Unittest Suite
python -m unittest discover -s tests

# 5. Run Multi-Phase Capabilities & RAG Triad Test
python tests/test_autonomous_4_phases.py
```

---

## 📂 Repository Directory Layout

```
CortextStudio/
├── .agent/                  # Subagent role prompts & skill definitions
├── .claude/                 # Claude swarm configuration (.claude/config.json)
├── docs/                    # Architectural Master Guide & specifications
├── knowledge_vault/         # Second Brain wiki pages & pillars configuration
│   ├── 01_raw_inputs/       # Unprocessed research notes & audio transcripts
│   ├── 02_wiki_pages/       # Curated Open Knowledge wiki pages ([[wikilinks]])
│   └── pillars_config.json  # 20-Pillar domain configuration
├── memory/                  # Vector memory, RAG traces, and analytics caches
├── scripts/                 # Utility scripts (download_installers.py, export_clean_template.py)
├── src/
│   ├── core/                # Core engine, hybrid retriever, and pulse generators
│   ├── dashboard/           # FastAPI web server, static HTML5/CSS/JS frontend
│   └── factory/             # Dark Factory schemas, ticket queue, and publishing matrix
├── tests/                   # Evaluation flywheel dataset, synthetic mocks, unittest suites
├── setup.bat                # Windows self-service installer
├── setup.sh                 # Linux/macOS self-service installer
├── start_dashboard.bat      # Windows dashboard launcher
├── start_dashboard.sh       # Linux/macOS dashboard launcher
├── pyproject.toml           # Python package & dependency metadata
└── README.md                # System documentation
```

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:
1. Fork [joperjoker/CortextStudio](https://github.com/joperjoker/CortextStudio).
2. Create a feature branch (`git checkout -b feature/amazing-feature`).
3. Ensure all tests pass (`python tests/evals/run_evals.py`).
4. Commit your changes (`git commit -m 'feat: add amazing capability'`).
5. Open a Pull Request.

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.
