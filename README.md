# Cortex Studio 🧠⚡
> **Personal Second Brain & Multi-Agent Workbench**

Welcome to **Cortex Studio** ([joperjoker/CortextStudio](https://github.com/joperjoker/CortextStudio)), a personal, open-source AI workstation that connects your notes, research, and Second Brain knowledge vault with autonomous multi-agent swarms.

---

### 🚀 Key Features

* **🧠 Second Brain & Knowledge Vault**: Integrated Open Knowledge Format wiki, AST Knowledge Graph, and hybrid RAG vector search across your notes and research.
* **🤖 Multi-Agent Swarm Workbench**: 7 specialist AI agents (`supervisor`, `planner`, `context_architect`, `coder_backend`, `coder_frontend`, `validator_qa`, `publisher_ops`) isolated in Git worktrees with 4,000-token context boundary clamping.
* **⚡ Dark Factory & Content Engine**: Automated daily research, pulse creation, and multi-channel publishing to Substack, Twitter/X, LinkedIn, and Markdown blogs.
* **🖥️ Web Command Center & GUI**: Interactive web dashboard running locally at `http://127.0.0.1:8000` for chat, telemetry, model pulling, and `.env` settings management.
* **📦 100% Local & Cloud Flexible**: Works offline out-of-the-box with Ollama / embedded vectors, or connects to Anthropic, OpenAI, and Gemini APIs.

---

### ⚡ Quick Start

#### 1. Clone & Run Self-Service Setup
```powershell
# Clone the repository
git clone https://github.com/joperjoker/CortextStudio.git
cd CortextStudio

# Windows Setup
.\setup.bat

# Linux / macOS Setup
chmod +x setup.sh
./setup.sh
```

#### 2. Launch the Web Command Center
```powershell
# Windows
.\start_dashboard.bat

# Linux / macOS
./start_dashboard.sh
```
Open **[http://127.0.0.1:8000](http://127.0.0.1:8000)** in your browser.

---

### 📖 Documentation
All architectural specifications, subagent system prompts, and memory models are documented in `docs/Master_Guide.md` and accessible live in the **Master Guide** tab of the Web Dashboard.

---

### 🛡️ Repository & License
* **Repository**: [https://github.com/joperjoker/CortextStudio](https://github.com/joperjoker/CortextStudio)
* **License**: MIT License
