# Project Directory Tree & File Inventory

This document provides the complete tree layout and file detail inventory across all **545 active files** and **92 subdirectories** in `my-personal-agent` (**Antigravity AI OS / RGOGC Meta-Orchestrator**).

---

## 1. Directory Structure Topology Tree

```
my-personal-agent/
├── .agent/                             (Custom Agent Skills & System Instructions)
│   ├── roles/                          (Agent role definitions)
│   ├── rules/                          (Agent execution constraints)
│   └── skills/                         (Domain skills: Instagram, Substack, Auditing)
├── .claude/                            (Claude Swarm Framework RGOGC v2.4.0)
│   ├── config.json                     (Swarm config, tool allowlists, token budgets)
│   └── agents/                         (7 Specialist subagent system prompts)
│       ├── supervisor.md
│       ├── context_architect.md
│       ├── planner.md
│       ├── coder_backend.md
│       ├── coder_frontend.md
│       ├── validator_qa.md
│       └── publisher_ops.md
├── .github/                            (GitHub Actions CI/CD)
│   └── workflows/
│       └── social_media_publisher.yml (Scheduled publishing workflow)
├── .obsidian/                          (Obsidian Vault configuration)
├── .understand-anything/               (AST Knowledge Graph)
│   └── knowledge-graph.json            (213 nodes, 268 edges)
├── .worktrees/                         (Isolated Git Worktrees for Swarm refactoring)
├── docs/                               (System Architecture Documentation)
│   ├── Master_Guide.md                 (Single Source of Truth Manual)
│   ├── PROJECT_STRUCTURE.md            (System Repository Catalog)
│   └── MEMORY.md                       (Hybrid RAG & Vector Specification)
├── infrastructure/                     (Infrastructure & Image Generation)
│   └── comfyui/                        (FLUX.1 workflows & download script)
├── knowledge_vault/                    (Cognitive Second Brain - Open Knowledge Format)
│   ├── 01_raw_inputs/                  (Raw inputs & .gitkeep)
│   ├── 02_wiki_pages/                  (68 Curated wikilink-connected articles)
│   ├── 03_outputs/                     (Output deliverables & reports)
│   └── 04_user_profile/                (Starter templates: goals, style, preferences)
├── logs/                               (Execution journals & logs)
├── memory/                             (Vector database & runtime ledgers)
│   └── factory_vectors.json            (Transactional vector memory)
├── pulses/                             (Staged DaddyLearns content pulses)
├── scripts/                            # Operational runners & installers
│   ├── download_models.py              (On-demand FLUX.1 model weight downloader)
│   ├── export_clean_template.py        (Clean template packaging pipeline)
│   ├── run_publisher_queue.py          (Factory queue runner)
│   └── run_pending_ingestions.py       (Second brain batch ingest)
├── src/                                (Core Source Code)
│   ├── core/                           (Engine, routing, pulse, services, utils)
│   ├── dashboard/                      (FastAPI command center on Port 8000 & UI)
│   ├── factory/                        (Dark factory MCP server & orchestrator)
│   └── memory/                         (14-agent cognitive map-reduce & wiki linter)
├── tests/                              (Automated Test & Evaluation Flywheel)
│   ├── evals/                          (31 Golden Benchmark test cases & runner)
│   ├── synthetic_fixtures.py           (Zero-daemon offline test mocks)
│   └── test_*.py                       (20 Unit Test Suites)
├── tools/                              (Standalone verification entry points)
├── structure/                          (Graph topology catalog & interactive visualizer)
├── .env.example                        (Fully documented configuration template)
├── .gitignore                          (Strict ignore rules for secrets & heavy models)
├── CLAUDE.md                           (RGOGC Meta-Orchestrator protocol)
├── pyproject.toml / requirements.txt   (Standardized dependency definitions)
├── README.md                           (Quickstart guide & runbooks)
├── setup.bat / setup.sh                (1-click cross-platform bootstrap installers)
├── SOUL.md                             (Agent identity & reference dictionary)
└── start_dashboard.bat                 (Command center launcher)
```

---

## 2. Comprehensive File Inventory & Detail Matrix

| Relative Path | Line Count | Size (Bytes) | Category | Primary Exports & Module Responsibility |
| :--- | :--- | :--- | :--- | :--- |
| `.agent/skills/Content_Auditing_Skill.md` | 7 | 563 | `.agent` | - |
| `.agent/skills/Core_System_Rules_Skill.md` | 7 | 507 | `.agent` | - |
| `.agent/skills/Instagram_Copywriting_Skill.md` | 7 | 358 | `.agent` | - |
| `.agent/skills/Substack_Writer_Skill.md` | 10 | 441 | `.agent` | - |
| `.antigravity/playbooks/ai_os_database.db` | 18 | 12,288 | `.antigravity` | - |
| `.antigravity/playbooks/test_qa_key.json` | 3 | 22 | `.antigravity` | - |
| `.claude/agents/coder_backend.md` | 23 | 1,236 | `.claude` | - |
| `.claude/agents/coder_frontend.md` | 23 | 1,380 | `.claude` | - |
| `.claude/agents/context_architect.md` | 20 | 1,149 | `.claude` | - |
| `.claude/agents/planner.md` | 20 | 1,231 | `.claude` | - |
| `.claude/agents/publisher_ops.md` | 21 | 1,100 | `.claude` | - |
| `.claude/agents/supervisor.md` | 28 | 1,694 | `.claude` | - |
| `.claude/agents/validator_qa.md` | 22 | 1,337 | `.claude` | - |
| `.claude/config.json` | 175 | 4,901 | `.claude` | - |
| `.env` | 41 | 1,955 | `root` | - |
| `.env.example` | 74 | 3,206 | `root` | - |
| `.github/CONTRIBUTING.md` | 41 | 969 | `.github` | - |
| `.github/dependabot.yml` | 7 | 137 | `.github` | - |
| `.github/FUNDING.yml` | 14 | 879 | `.github` | - |
| `.github/ISSUE_TEMPLATE.md` | 36 | 606 | `.github` | - |
| `.github/PULL_REQUEST_TEMPLATE.md` | 44 | 1,323 | `.github` | - |
| `.github/SECURITY.md` | 54 | 1,161 | `.github` | - |
| `.github/stale.yml` | 19 | 753 | `.github` | - |
| `.github/SUPPORT.md` | 65 | 1,629 | `.github` | - |
| `.github/workflows/social_media_publisher.yml` | 45 | 1,471 | `.github` | - |
| `.gitignore` | 113 | 1,430 | `root` | - |
| `.harness_transaction_log.json` | 18 | 459 | `root` | - |
| `.hermes/workspace-state.json` | 4 | 73 | `.hermes` | - |
| `.obsidian/app.json` | 16 | 261 | `.obsidian` | - |
| `.obsidian/appearance.json` | 1 | 2 | `.obsidian` | - |
| `.obsidian/core-plugins.json` | 33 | 696 | `.obsidian` | - |
| `.obsidian/graph.json` | 22 | 557 | `.obsidian` | - |
| `.obsidian/workspace.json` | 222 | 7,179 | `.obsidian` | - |
| `.understand-anything/knowledge-graph.json` | 3771 | 116,379 | `.understand-anything` | - |
| `.windsurfrules` | 25 | 1,631 | `root` | - |
| `CLAUDE.md` | 122 | 12,852 | `root` | - |
| `docs/architecture_overview.md` | 97 | 5,378 | `docs` | - |
| `docs/Hermes_Agent_AGENTS.md` | 34 | 2,137 | `docs` | - |
| `docs/Hermes_Agent_ARCHITECTURE.md` | 29 | 1,367 | `docs` | - |
| `docs/Hermes_Agent_HEARTBEAT.md` | 14 | 690 | `docs` | - |
| `docs/Hermes_Agent_IDENTITY.md` | 23 | 709 | `docs` | - |
| `docs/Hermes_Agent_SOUL.md` | 59 | 2,093 | `docs` | - |
| `docs/Hermes_Agent_TOOLS.md` | 11 | 753 | `docs` | - |
| `docs/Hermes_Agent_USER.md` | 23 | 534 | `docs` | - |
| `docs/hermes_architecture_report.md` | 178 | 19,078 | `docs` | - |
| `docs/INSTAGRAM_API_HANDOVER.md` | 15 | 946 | `docs` | - |
| `docs/Master_Guide.md` | 22 | 589 | `docs` | - |
| `docs/MCP_TOOLS.md` | 57 | 1,362 | `docs` | - |
| `docs/MEMORY.md` | 57 | 3,626 | `docs` | - |
| `docs/PROJECT_STRUCTURE.md` | 128 | 9,456 | `docs` | - |
| `docs/second_brain_architecture_audit.md` | 69 | 5,339 | `docs` | - |
| `docs/software_factory_architecture_audit.md` | 48 | 3,983 | `docs` | - |
| `infrastructure/comfyui/docker-compose.yml` | 21 | 530 | `infrastructure` | - |
| `infrastructure/comfyui/downloader.ps1` | 32 | 1,711 | `infrastructure` | - |
| `infrastructure/comfyui/input/example.png` | 207 | 8,589 | `infrastructure` | - |
| `infrastructure/comfyui/output/.gitkeep` | 1 | 2 | `infrastructure` | - |
| `infrastructure/comfyui/output/_output_images_will_be_put_here` | 0 | 0 | `infrastructure` | - |
| `infrastructure/comfyui/setup_flux.ps1` | 109 | 4,911 | `infrastructure` | - |
| `infrastructure/resource_orchestrator.service` | 14 | 385 | `infrastructure` | - |
| `knowledge_vault/01_raw_inputs/.gitkeep` | 1 | 14 | `knowledge_vault` | - |
| `knowledge_vault/01_raw_inputs/Diagnostic_Note.md` | 10 | 182 | `knowledge_vault` | - |
| `knowledge_vault/01_raw_inputs/dummy.txt` | 1 | 48 | `knowledge_vault` | - |
| `knowledge_vault/01_raw_inputs/mid_century_modern_principles.txt` | 6 | 741 | `knowledge_vault` | - |
| `knowledge_vault/01_raw_inputs/mid_century_teak_wood_craft.txt` | 7 | 1,039 | `knowledge_vault` | - |
| `knowledge_vault/01_raw_inputs/scouted/hermes_agent_core_scout_input.md` | 6 | 248 | `knowledge_vault` | - |
| `knowledge_vault/01_raw_inputs/scouted/maestro_scout_input.md` | 6 | 188 | `knowledge_vault` | - |
| `knowledge_vault/01_raw_inputs/scouted/paperclip_scout_input.md` | 6 | 214 | `knowledge_vault` | - |
| `knowledge_vault/01_raw_inputs/system_architecture_seed.txt` | 19 | 2,243 | `knowledge_vault` | - |
| `knowledge_vault/01_raw_inputs/voice_notes/.gitkeep` | 1 | 2 | `knowledge_vault` | - |
| `knowledge_vault/01_raw_inputs/voice_notes/voice_thought_20260825_060018.md` | 8 | 213 | `knowledge_vault` | - |
| `knowledge_vault/01_raw_inputs/voice_notes/voice_thought_20260825_061006.md` | 8 | 250 | `knowledge_vault` | - |
| `knowledge_vault/01_raw_inputs/voice_notes/voice_thought_20260825_061007.md` | 8 | 213 | `knowledge_vault` | - |
| `knowledge_vault/01_raw_inputs/voice_notes/voice_thought_20260825_061024.md` | 8 | 250 | `knowledge_vault` | - |
| `knowledge_vault/01_raw_inputs/voice_notes/voice_thought_20260825_061025.md` | 8 | 213 | `knowledge_vault` | - |
| `knowledge_vault/01_raw_inputs/voice_notes/voice_thought_20260825_061233.md` | 8 | 213 | `knowledge_vault` | - |
| `knowledge_vault/01_raw_inputs/voice_notes/voice_thought_20260825_082033.md` | 8 | 250 | `knowledge_vault` | - |
| `knowledge_vault/01_raw_inputs/voice_notes/voice_thought_20260825_082034.md` | 8 | 213 | `knowledge_vault` | - |
| `knowledge_vault/01_raw_inputs/voice_notes/voice_thought_20260829_092218.md` | 8 | 250 | `knowledge_vault` | - |
| `knowledge_vault/01_raw_inputs/voice_notes/voice_thought_20260829_092219.md` | 8 | 213 | `knowledge_vault` | - |
| `knowledge_vault/01_raw_inputs/voice_notes/voice_thought_20260829_092427.md` | 8 | 250 | `knowledge_vault` | - |
| `knowledge_vault/01_raw_inputs/voice_notes/voice_thought_20260829_092429.md` | 8 | 213 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/concepts/Clean_Lines.md` | 6 | 318 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/concepts/Development_Swarm.md` | 4 | 176 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/concepts/Dopamine_Architecture.md` | 27 | 1,791 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/concepts/Dopamine_Classroom_Motivation.md` | 31 | 1,921 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/concepts/Dovetail_Joint.md` | 6 | 328 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/concepts/Functionalism.md` | 5 | 239 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/concepts/Graphify.md` | 4 | 103 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/concepts/GraphRAG.md` | 7 | 164 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/concepts/Indoor-outdoor_transition.md` | 7 | 371 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/concepts/Joinery.md` | 7 | 340 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/concepts/Joinery_Techniques.md` | 7 | 365 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/concepts/Knowledge_Synthesiser.md` | 6 | 331 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/concepts/Metacognition_Habits_Self_Study.md` | 25 | 1,547 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/concepts/Mortise_and_Tenon.md` | 6 | 272 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/concepts/Natural_Oils.md` | 9 | 399 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/concepts/Open_Knowledge_Format.md` | 46 | 2,814 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/concepts/Operational_Swarms.md` | 6 | 335 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/concepts/Organic_curves.md` | 6 | 255 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/concepts/Organic_Functionalism.md` | 7 | 395 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/concepts/Primary_Structural_Material.md` | 5 | 224 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/concepts/Production_Swarm.md` | 11 | 393 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/concepts/Seamless_Indoor-Outdoor_Transition.md` | 5 | 229 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/concepts/Self-healing_Systems.md` | 25 | 1,813 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/concepts/Tapered_legs.md` | 5 | 208 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/concepts/Video_Random_Access_Memory_Orchestrator.md` | 13 | 538 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/concepts/Working_Memory_Limits.md` | 25 | 1,399 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/entities/Alpha_Centauri.md` | 22 | 1,364 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/entities/Antigravity.md` | 47 | 3,618 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/entities/Antigravity_Agent_Ecosystem.md` | 7 | 345 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/entities/Antigravity_Agent_Ecosystem_Architecture_Summary.md` | 7 | 412 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/entities/Antigravity_Artificial_Intelligence.md` | 38 | 2,997 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/entities/Antigravity_Operating_System.md` | 28 | 2,121 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/entities/ComfyUI.md` | 10 | 342 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/entities/Copilot.md` | 32 | 2,581 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/entities/Danish_Cabinetmakers.md` | 7 | 372 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/entities/Eames_Lounge_Chair.md` | 6 | 310 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/entities/Hermes_Agent.md` | 4 | 129 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/entities/Hermes_Agent_and_Antigravity_Agent_Ecosystem_Architecture_Summary.md` | 8 | 475 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/entities/Ollama.md` | 4 | 133 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/entities/Seek_Database.md` | 5 | 187 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/index.md` | 105 | 6,776 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/literature/Reviewed_Content.md` | 34 | 2,646 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/literature/Scouted_hermes_agent_core.md` | 18 | 965 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/literature/Scouted_maestro.md` | 18 | 915 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/literature/Scouted_paperclip.md` | 18 | 942 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/topics/AI-Integrated_Project.md` | 60 | 3,351 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/topics/Automated_Iterative_Improvement.md` | 35 | 2,860 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/topics/Cognitive_Neuroscience.md` | 24 | 638 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/topics/Content_Verification_Status.md` | 27 | 1,809 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/topics/Daily_Notes_&_Long-Term_Curated_Memories.md` | 5 | 284 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/topics/Decentralized_Autonomous_Organization.md` | 31 | 2,117 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/topics/Emotional_Regulation.md` | 51 | 4,188 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/topics/Expansive_Glass_Window_Panes.md` | 6 | 307 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/topics/Hardware_Orchestration_and_Safety.md` | 13 | 499 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/topics/Job_Application_Automation.md` | 42 | 2,844 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/topics/Knowledge_Graphs.md` | 33 | 2,347 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/topics/Large_Language_Models.md` | 37 | 2,746 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/topics/Mid-century_modern.md` | 4 | 156 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/topics/Mid-Century_Modern_Design.md` | 7 | 384 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/topics/Mid-Century_Modern_Design_and_Teak_Wood_Furniture.md` | 31 | 1,570 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/topics/Mid-Century_Modern_Design_Principles_and_Materials.md` | 8 | 453 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/topics/Mid-Century_Modern_Design_Principles_and_Teak_Wood_Furniture.md` | 7 | 446 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/topics/Modern_Pedagogy.md` | 16 | 357 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/topics/Modular_Furniture.md` | 8 | 409 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/topics/Personal_Agent_Ecosystem_Architecture_Summary.md` | 6 | 294 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/topics/Post-War_Urban_Living_Spaces.md` | 7 | 406 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/topics/Retrieval_Practice_Adult_Upskilling.md` | 25 | 1,529 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/topics/Scandinavian_Modernism.md` | 6 | 335 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/topics/Scandinavian_Modernism_and_Teak_Wood_Craftsmanship.md` | 19 | 1,048 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/topics/System_Infrastructure.md` | 8 | 445 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/topics/Teak_wood.md` | 20 | 1,153 | `knowledge_vault` | - |
| `knowledge_vault/02_wiki_pages/topics/Workflow_AI_Integration.md` | 40 | 2,907 | `knowledge_vault` | - |
| `knowledge_vault/03_outputs/reports/.gitkeep` | 1 | 27 | `knowledge_vault` | - |
| `knowledge_vault/04_user_profile/goals.md` | 12 | 678 | `knowledge_vault` | - |
| `knowledge_vault/04_user_profile/preferences.md` | 17 | 845 | `knowledge_vault` | - |
| `knowledge_vault/04_user_profile/style.md` | 16 | 756 | `knowledge_vault` | - |
| `knowledge_vault/operational_log.md` | 34 | 2,330 | `knowledge_vault` | - |
| `knowledge_vault/pillars_config.json` | 255 | 9,948 | `knowledge_vault` | - |
| `knowledge_vault/tldr_evaluations/2026-08-15_tldr_tech_digest.md` | 40 | 2,509 | `knowledge_vault` | - |
| `knowledge_vault/tldr_evaluations/Daily_Scout_acme_corp.md` | 12 | 533 | `knowledge_vault` | - |
| `knowledge_vault/tldr_evaluations/Daily_Scout_globaltech_industries.md` | 12 | 557 | `knowledge_vault` | - |
| `knowledge_vault/tldr_evaluations/Daily_Scout_nexus_dynamics.md` | 12 | 543 | `knowledge_vault` | - |
| `LICENSE` | 21 | 1,088 | `root` | - |
| `memory/analytics_cache.json` | 93 | 3,570 | `memory` | - |
| `memory/eval_flywheel_history.json` | 9 | 234 | `memory` | - |
| `memory/factory_vectors.json` | 1 | 4 | `memory` | - |
| `memory/ingestion_stats.json` | 6 | 156 | `memory` | - |
| `memory/quarantine_audio/voice_1786356266.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1786356290.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1786356307.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1786363914.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1786364456.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1786790824.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1786790944.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1786791360.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1786791456.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1786791772.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1786791987.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1786792157.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1786794152.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1786794900.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1786797493.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1786797903.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1786797984.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1786798515.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1786798544.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1786799739.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1786800558.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1786800709.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1787407745.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1787407866.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1787407883.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1787408018.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1787482153.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1787482295.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1787482308.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1787608549.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1787608818.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1787609406.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1787609424.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1787609553.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1787617233.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1787966538.ogg` | 1 | 37 | `memory` | - |
| `memory/quarantine_audio/voice_1787966667.ogg` | 1 | 37 | `memory` | - |
| `memory/rag_triad_latest.json` | 91 | 2,688 | `memory` | - |
| `memory/trajectory_log.json` | 1 | 2 | `memory` | - |
| `memory/wiki_health_report.json` | 198 | 6,251 | `memory` | - |
| `plugin-package.json` | 19 | 388 | `root` | - |
| `pulses/.gitkeep` | 1 | 2 | `pulses` | - |
| `pulses/20260829_0923_metacognition habits to foster/essay_title.txt` | 1 | 15 | `pulses` | - |
| `pulses/20260829_0923_metacognition habits to foster/image_prompt.txt` | 0 | 0 | `pulses` | - |
| `pulses/20260829_0923_metacognition habits to foster/instagram_caption.txt` | 1 | 16 | `pulses` | - |
| `pulses/20260829_0923_metacognition habits to foster/substack_essay.md` | 2 | 442 | `pulses` | - |
| `pulses/20260829_0924_understanding working memory limits in/essay_title.txt` | 1 | 15 | `pulses` | - |
| `pulses/20260829_0924_understanding working memory limits in/image_prompt.txt` | 0 | 0 | `pulses` | - |
| `pulses/20260829_0924_understanding working memory limits in/instagram_caption.txt` | 1 | 16 | `pulses` | - |
| `pulses/20260829_0924_understanding working memory limits in/substack_essay.md` | 2 | 442 | `pulses` | - |
| `pulses/20260829_0925_scaffolding complex coding concepts for/essay_title.txt` | 1 | 15 | `pulses` | - |
| `pulses/20260829_0925_scaffolding complex coding concepts for/image_prompt.txt` | 0 | 0 | `pulses` | - |
| `pulses/20260829_0925_scaffolding complex coding concepts for/instagram_caption.txt` | 1 | 16 | `pulses` | - |
| `pulses/20260829_0925_scaffolding complex coding concepts for/substack_essay.md` | 2 | 442 | `pulses` | - |
| `pulses/LATEST_IG/essay_title.txt` | 1 | 15 | `pulses` | - |
| `pulses/LATEST_IG/image_prompt.txt` | 0 | 0 | `pulses` | - |
| `pulses/LATEST_IG/instagram_caption.txt` | 1 | 16 | `pulses` | - |
| `pulses/LATEST_IG/substack_essay.md` | 2 | 442 | `pulses` | - |
| `pulses/live_demo_post/essay_title.txt` | 1 | 59 | `pulses` | - |
| `pulses/live_demo_post/generated_image.jpg` | 2 | 52 | `pulses` | - |
| `pulses/live_demo_post/instagram_caption.txt` | 5 | 328 | `pulses` | - |
| `pulses/live_demo_post/substack_essay.md` | 7 | 481 | `pulses` | - |
| `pyproject.toml` | 58 | 1,494 | `root` | - |
| `README.md` | 12 | 356 | `root` | - |
| `requirements.txt` | 32 | 580 | `root` | - |
| `scripts/competitors.txt` | 3 | 47 | `scripts` | - |
| `scripts/consolidate_docs.py` | 56 | 2,243 | `scripts` | - |
| `scripts/daily_research_swarm.py` | 160 | 7,294 | `scripts` | log_stage, run_daily_autonomous_cycle |
| `scripts/download_models.py` | 100 | 3,907 | `scripts` | download_file, main |
| `scripts/export_clean_template.py` | 98 | 2,825 | `scripts` | should_exclude, export_clean_distribution |
| `scripts/generate_structure_catalog.py` | 934 | 37,532 | `scripts` | collect_nodes_and_edges, build_readme, build_directory_tree, build_dependency_graph, build_module_relationships, build_interactive_html |
| `scripts/rotate_logs.py` | 77 | 3,142 | `scripts` | rotate_and_compress_log_file |
| `scripts/run_pending_ingestions.py` | 122 | 6,511 | `scripts` | process_pending_ingestions |
| `scripts/run_production_harness.py` | 142 | 5,937 | `scripts` | main |
| `scripts/run_publisher_queue.py` | 55 | 2,266 | `scripts` | main |
| `scripts/system_diagnostic.py` | 69 | 2,122 | `scripts` | check_port, check_ollama, check_comfyui, check_imports, run_diagnostics |
| `scripts/validate_end_to_end_pipeline.py` | 280 | 10,614 | `scripts` | EndToEndPipelineValidator, main |
| `scripts/workspace_cleanup_audit.py` | 175 | 8,491 | `scripts` | setup_audit_logger, WorkspaceCleanupAuditor |
| `setup.bat` | 85 | 3,091 | `root` | - |
| `setup.sh` | 76 | 2,872 | `root` | - |
| `skills/start_database_server_and_run_migrations.py` | 17 | 545 | `skills` | execute_skill |
| `src/core/config/prompt_contract_validator.py` | 97 | 3,683 | `src/core` | PromptContractValidator |
| `src/core/config/settings.py` | 29 | 930 | `src/core` | calculate_task_complexity |
| `src/core/engine/agent_runner.py` | 91 | 3,123 | `src/core` | get_existing_graph, run_agent, main |
| `src/core/engine/async_database_pool.py` | 146 | 6,823 | `src/core` | AsynchronousDatabaseConnectionPool, TransactionRetryCoordinator, verify_high_concurrency_workload |
| `src/core/engine/autonomous_execution_sandbox.py` | 114 | 4,170 | `src/core` | AutonomousExecutionSandbox |
| `src/core/engine/bootstrap_hermes.ps1` | 184 | 8,462 | `src/core` | - |
| `src/core/engine/dreaming_job.py` | 213 | 8,983 | `src/core` | DreamingJob |
| `src/core/engine/eval_flywheel.py` | 323 | 13,620 | `src/core` | EvalFlywheel |
| `src/core/engine/harness.py` | 287 | 12,644 | `src/core` | AdaptiveBlackboard, IngestionHarness |
| `src/core/engine/meta_harness.py` | 121 | 5,425 | `src/core` | MetaHarness |
| `src/core/engine/multi_tier_feedback_loop.py` | 123 | 5,087 | `src/core` | MultiTierFeedbackLoop |
| `src/core/engine/optimize_ollama.ps1` | 22 | 872 | `src/core` | - |
| `src/core/engine/os_data_layer.py` | 113 | 4,443 | `src/core` | EventBroker, GlobalNamespace |
| `src/core/engine/preflight_harness_validator.py` | 159 | 5,743 | `src/core` | PreFlightHarnessValidator |
| `src/core/engine/protocol.py` | 24 | 851 | `src/core` | AgentMessage, BaseAgent |
| `src/core/engine/refiner_loop.py` | 96 | 3,484 | `src/core` | RefinerEngine |
| `src/core/engine/sandbox_validator.py` | 60 | 2,208 | `src/core` | SandboxValidator |
| `src/core/engine/scheduler_daemon.py` | 144 | 5,584 | `src/core` | SchedulerDaemon |
| `src/core/engine/sync_engine.py` | 414 | 17,337 | `src/core` | log, read_file, build_agent_definitions, get_specialist_skills, sync_hermes_json, sync_hermes_skills_dir |
| `src/core/engine/worktree_swarm_manager.py` | 223 | 8,911 | `src/core` | WorktreeSwarmManager |
| `src/core/graph/__init__.py` | 6 | 316 | `src/core` | - |
| `src/core/graph/art_director_node.py` | 35 | 1,570 | `src/core` | art_director_node |
| `src/core/graph/communicator_node.py` | 46 | 2,118 | `src/core` | communicator_node |
| `src/core/graph/critic_node.py` | 53 | 2,194 | `src/core` | critic_node |
| `src/core/graph/director_node.py` | 30 | 1,248 | `src/core` | director_node |
| `src/core/graph/generator_node.py` | 27 | 1,191 | `src/core` | generator_node |
| `src/core/graph/memory_compression_node.py` | 112 | 3,924 | `src/core` | call_llm, chunk_text_sliding_window, memory_compression_node |
| `src/core/graph/resilient_orchestrator.py` | 107 | 4,187 | `src/core` | ResilientOrchestrator |
| `src/core/graph/state.py` | 26 | 624 | `src/core` | GraphState |
| `src/core/graph/utils.py` | 244 | 10,019 | `src/core` | log, flush_model, prepare_vram_for_agent, scrub_response, validate_response_hygiene, call_ollama_agent |
| `src/core/graph/visual_evaluator_node.py` | 27 | 1,051 | `src/core` | visual_evaluator_node |
| `src/core/graph/workflow.py` | 238 | 8,781 | `src/core` | image_generation_node, ingestion_and_alert_node, critique_routing_edge, build_workflow_graph |
| `src/core/ingestion/ingestion_guardian.py` | 67 | 2,491 | `src/core` | IngestionSOP |
| `src/core/mcp/__init__.py` | 1 | 22 | `src/core` | - |
| `src/core/mcp/comfyui_server.py` | 195 | 7,281 | `src/core` | generate_image |
| `src/core/mcp/dynamic_workspace_mount.py` | 176 | 7,933 | `src/core` | DynamicWorkspaceMountManager, model_context_protocol_request_workspace_mount, verify_dynamic_mount_protocol |
| `src/core/mcp/harness_server.py` | 101 | 4,162 | `src/core` | harness_verify_python_syntax, harness_save_checkpoint, harness_compress_context |
| `src/core/mcp/seekdb_server.py` | 280 | 11,186 | `src/core` | get_embedding_function, get_db_client, query_seekdb, ingest_seekdb, security_scan, process_document_to_second_brain |
| `src/core/memory/reflections_database.json` | 10 | 233 | `src/core` | - |
| `src/core/pulse/daddylearns_pulse.py` | 595 | 27,956 | `src/core` | verify_hybrid_models, load_deduplication_log, log_published_content, load_skill, get_topic_pillars, log |
| `src/core/pulse/deduplication_log.json` | 1 | 862 | `src/core` | - |
| `src/core/pulse/factory_scheduler.py` | 130 | 5,488 | `src/core` | signal_handler, run_threaded, execute_seekdb_audit, execute_architecture_update, dummy_job, execute_daddylearns_pulse |
| `src/core/pulse/forensics_triage.py` | 84 | 3,430 | `src/core` | parse_trace_log, package_payload, generate_diagnostic_prompt, collect_and_triage |
| `src/core/pulse/media_ops.py` | 165 | 6,244 | `src/core` | log, generate_image_comfyui, apply_visual_style_matrix |
| `src/core/pulse/memtrain_validator.py` | 95 | 3,261 | `src/core` | extract_entities, run_validation |
| `src/core/pulse/model_quantiser.py` | 57 | 2,127 | `src/core` | main |
| `src/core/pulse/orchestrator.py` | 269 | 11,827 | `src/core` | dispatch_inference, MaxRetriesExceeded, log_trace, get_state, update_state, run_orchestrator |
| `src/core/pulse/planner.py` | 16 | 1,370 | `src/core` | generate_planner_prompt |
| `src/core/pulse/pulse_daemon.py` | 44 | 1,577 | `src/core` | run_pulse |
| `src/core/pulse/pulse_state.bin` | 5 | 1,945 | `src/core` | - |
| `src/core/pulse/refactor_pipeline.py` | 101 | 3,668 | `src/core` | synthesize_reflections, main |
| `src/core/pulse/researcher.py` | 69 | 2,426 | `src/core` | generate_sub_queries, search_reflections, format_research_payload |
| `src/core/pulse/sweep_and_publish.py` | 64 | 2,536 | `src/core` | sweep_and_publish |
| `src/core/pulse/tldr_tech_scout.py` | 317 | 12,817 | `src/core` | fetch_github_metadata, scan_web_tldr, evaluate_repo_for_agent, send_whatsapp_digest_alert, run_tldr_tech_scout, auto_ingest_scouted_repositories |
| `src/core/pulse/verify_live_auth.py` | 69 | 3,090 | `src/core` | verify_substack_auth, verify_instagram_auth, main |
| `src/core/pulse/visual_style_matrix.json` | 8 | 281 | `src/core` | - |
| `src/core/pulse/vram_orchestrator.py` | 133 | 4,910 | `src/core` | VRAMOrchestrator |
| `src/core/routing/execution_guardrail.py` | 111 | 4,038 | `src/core` | ExecutionGuardrail |
| `src/core/routing/hardware_optimized_context_manager.py` | 158 | 6,484 | `src/core` | HardwareOptimizedContextManager |
| `src/core/routing/hybrid_graph_retriever.py` | 409 | 18,476 | `src/core` | HybridGraphRetriever |
| `src/core/routing/intent_router.py` | 277 | 12,183 | `src/core` | get_proactive_warnings, call_large_language_model, get_progressive_context, classify_intent, main |
| `src/core/routing/knowledge_retrieval.py` | 240 | 9,493 | `src/core` | ResponseScrubber, get_embedding_function, query_seekdb, call_llm, classify_retrieval_strategy, query_knowledge_graph |
| `src/core/routing/quarantine_sanitizer.py` | 113 | 4,258 | `src/core` | QuarantineSanitizer |
| `src/core/services/__init__.py` | 1 | 15 | `src/core` | - |
| `src/core/services/agent_harness.py` | 78 | 3,098 | `src/core` | TelemetryReporter, harness_optimise_query |
| `src/core/services/browser_service.py` | 292 | 11,056 | `src/core` | extract_clean_text_from_html, fetch_dynamic_and_deep, fetch_and_extract |
| `src/core/services/context_compressor.py` | 20 | 579 | `src/core` | ContextCompressor |
| `src/core/services/directory_observer.py` | 100 | 3,834 | `src/core` | AnalyticsUpdaterAgent, run_observer |
| `src/core/services/guardrail_controller.py` | 99 | 3,523 | `src/core` | GuardrailController |
| `src/core/services/handoff_orchestrator.py` | 139 | 6,610 | `src/core` | HandoffOrchestrator |
| `src/core/services/inference_service.py` | 285 | 10,822 | `src/core` | call_ollama_with_retry, chunk_text, summarise_with_wiki_links, ingest_to_knowledge_hub |
| `src/core/services/publish_service.py` | 198 | 9,153 | `src/core` | publish_to_substack, upload_to_catbox, publish_to_instagram |
| `src/core/services/repository_auditor.py` | 108 | 4,135 | `src/core` | run_audit |
| `src/core/services/resource_orchestrator.py` | 112 | 3,765 | `src/core` | write_state, get_ollama_processes, run_orchestrator |
| `src/core/services/search_service.py` | 81 | 2,520 | `src/core` | get_api_endpoint, execute_search |
| `src/core/services/trajectory_logger.py` | 67 | 2,214 | `src/core` | TrajectoryLogger |
| `src/core/services/verification_interceptor.py` | 103 | 4,536 | `src/core` | VerificationInterceptor |
| `src/core/state/agent_state.json` | 9 | 2,971 | `src/core` | - |
| `src/core/state/pending_execution_state.json` | 5 | 1,338 | `src/core` | - |
| `src/core/tools/build_knowledge_graph.py` | 113 | 4,749 | `src/core` | generate_knowledge_graph |
| `src/core/utils/__init__.py` | 1 | 15 | `src/core` | - |
| `src/core/utils/grounding_validator.py` | 136 | 5,535 | `src/core` | GroundingValidator |
| `src/core/utils/guardrails.py` | 103 | 3,774 | `src/core` | log, ResponseScrubber, validate_response_hygiene |
| `src/core/utils/hygiene_filter.py` | 71 | 2,881 | `src/core` | log, scrub_output |
| `src/core/utils/log_rotation_manager.py` | 105 | 4,243 | `src/core` | log_message, compress_file_to_gzip, rotate_logs |
| `src/core/utils/metrics.py` | 49 | 1,735 | `src/core` | calculate_automated_readability_index, calculate_caption_density |
| `src/core/utils/ollama_client.py` | 190 | 6,688 | `src/core` | clean_llm_response, call_ollama, call_ollama_with_telemetry |
| `src/core/utils/structured_output_healer.py` | 145 | 5,421 | `src/core` | StructuredOutputHealer |
| `src/dashboard/feature_expansion_router.py` | 218 | 9,100 | `src/dashboard` | ModelSwapRequest, KnowledgeIngestionResponse, update_environment_model_parameter, register_dashboard_expansion_routes |
| `src/dashboard/launcher.py` | 161 | 7,124 | `src/dashboard` | check_port, wait_for_port, main |
| `src/dashboard/server.py` | 2862 | 122,926 | `src/dashboard` | check_port, get_file_content_snippet, favicon, serve_dashboard, get_health, get_knowledge_analytics |
| `src/dashboard/static/css/styles.css` | 72 | 1,996 | `src/dashboard` | - |
| `src/dashboard/static/favicon.ico` | 1 | 2 | `src/dashboard` | - |
| `src/dashboard/static/index.html` | 1909 | 133,116 | `src/dashboard` | - |
| `src/dashboard/static/js/app.js` | 3473 | 162,463 | `src/dashboard` | - |
| `src/dashboard/websocket_playbook_router.py` | 170 | 7,235 | `src/dashboard` | WebSocketConnectionManager, PlaybookUpdateRequest, get_harness_telemetry_snapshot, register_websocket_and_playbook_routes |
| `src/factory/agents/coder_agent.py` | 24 | 1,163 | `src/factory` | CoderAgent |
| `src/factory/agents/context_agent.py` | 100 | 4,075 | `src/factory` | ContextAgent |
| `src/factory/agents/planner_agent.py` | 28 | 1,285 | `src/factory` | PlannerAgent |
| `src/factory/agents/publisher_agent.py` | 27 | 1,283 | `src/factory` | PublisherAgent |
| `src/factory/agents/validator_agent.py` | 27 | 1,155 | `src/factory` | ValidatorAgent |
| `src/factory/avd_snapshot.json` | 5 | 107 | `src/factory` | - |
| `src/factory/dark_factory_orchestrator.py` | 159 | 6,682 | `src/factory` | DarkFactoryOrchestrator |
| `src/factory/evaluator_rubric.json` | 7 | 618 | `src/factory` | - |
| `src/factory/factory_queue.json` | 12 | 316 | `src/factory` | - |
| `src/factory/ig_auth_verify.yaml` | 5 | 114 | `src/factory` | - |
| `src/factory/ig_verify.yaml` | 8 | 227 | `src/factory` | - |
| `src/factory/mcp_server.py` | 384 | 14,352 | `src/factory` | handle_mcp_request, main |
| `src/factory/product_spec_schema.json` | 41 | 1,318 | `src/factory` | - |
| `src/factory/projects_registry.json` | 41 | 846 | `src/factory` | - |
| `src/factory/prompt_compiler.py` | 46 | 1,287 | `src/factory` | PromptCompiler |
| `src/factory/publisher_matrix.py` | 193 | 7,335 | `src/factory` | PublisherMatrix |
| `src/factory/sandbox.Dockerfile` | 45 | 1,812 | `src/factory` | - |
| `src/factory/schema_definitions.py` | 85 | 3,891 | `src/factory` | FactoryTicket, KnowledgeSynthesisPayload, ContentPulseTicket, ProductSpecification, get_ticket_schema, validate_ticket |
| `src/factory/security_threat_model.json` | 7 | 299 | `src/factory` | - |
| `src/factory/semantic_guardrail.py` | 55 | 1,809 | `src/factory` | SemanticGuardrail |
| `src/factory/substack_auth.json` | 1 | 26,128 | `src/factory` | - |
| `src/factory/validation_gates.py` | 203 | 6,086 | `src/factory` | verify_schema, verify_static_analysis, build_docker_sandbox, run_in_sandbox, verify_sandbox, verify_dart_analysis |
| `src/factory/vector_memory.py` | 143 | 5,752 | `src/factory` | VectorMemory |
| `src/memory/ingestion/agentpedia_ingest.py` | 98 | 3,686 | `src/memory` | AgentpediaOrchestrator, main |
| `src/memory/ingestion/agents/command_agent.py` | 83 | 3,928 | `src/memory` | CommandAgent |
| `src/memory/ingestion/agents/documentation_agent.py` | 31 | 1,279 | `src/memory` | DocumentationAgent |
| `src/memory/ingestion/agents/evaluator.py` | 92 | 4,159 | `src/memory` | EvaluatorAgent |
| `src/memory/ingestion/agents/filter_agent.py` | 17 | 685 | `src/memory` | FilterAgent |
| `src/memory/ingestion/agents/gateway_agent.py` | 103 | 4,605 | `src/memory` | GatewayAgent |
| `src/memory/ingestion/agents/graph_engineer.py` | 98 | 4,202 | `src/memory` | GraphRAGAgent |
| `src/memory/ingestion/agents/judge_agent.py` | 44 | 1,788 | `src/memory` | JudgeAgent |
| `src/memory/ingestion/agents/map_reduce.py` | 52 | 2,081 | `src/memory` | MapReduceAgent |
| `src/memory/ingestion/agents/scraper_agent.py` | 58 | 2,199 | `src/memory` | ScraperAgent |
| `src/memory/ingestion/agents/storage_agent.py` | 101 | 4,612 | `src/memory` | StorageAgent |
| `src/memory/ingestion/agents/synthesizer.py` | 78 | 3,145 | `src/memory` | SynthesisAgent |
| `src/memory/ingestion/agents/wiki_agent.py` | 26 | 966 | `src/memory` | WikiAgent |
| `src/memory/ingestion/agents/wiki_merge.py` | 40 | 1,722 | `src/memory` | WikiMergeAgent |
| `src/memory/ingestion/agents/wiki_topic.py` | 21 | 963 | `src/memory` | TopicAgent |
| `src/memory/ingestion/ingest.py` | 183 | 7,626 | `src/memory` | log, extract_video_id, get_transcript_wsl, sanitise_url, calculate_dynamic_timeout, fetch_url_content |
| `src/memory/ingestion/orchestrator.py` | 68 | 3,458 | `src/memory` | IngestionOrchestrator |
| `src/memory/ingestion/wiki_engine.py` | 88 | 3,509 | `src/memory` | log, sanitize_filename, WikiOrchestrator, process_wiki_layer |
| `src/memory/wiki_maintainer.py` | 224 | 9,359 | `src/memory` | WikiMaintainer, run_wiki_maintenance |
| `src/mock_heavy/module_0.py` | 80 | 1,380 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_1.py` | 82 | 1,399 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_10.py` | 82 | 1,399 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_11.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_12.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_13.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_14.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_15.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_16.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_17.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_18.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_19.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_2.py` | 82 | 1,399 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_20.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_21.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_22.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_23.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_24.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_25.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_26.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_27.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_28.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_29.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_3.py` | 82 | 1,399 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_30.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_31.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_32.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_33.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_34.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_35.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_36.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_37.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_38.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_39.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_4.py` | 82 | 1,399 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_40.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_41.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_42.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_43.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_44.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_45.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_46.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_47.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_48.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_49.py` | 82 | 1,400 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_5.py` | 82 | 1,399 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_6.py` | 82 | 1,399 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_7.py` | 82 | 1,399 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_8.py` | 82 | 1,399 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/mock_heavy/module_9.py` | 82 | 1,399 | `src/mock_heavy` | DummyClass_0, DummyClass_1, DummyClass_2, DummyClass_3, DummyClass_4, DummyClass_5 |
| `src/tools/ai_studio_parser.py` | 17 | 612 | `src/tools` | fetch_prototyped_logic |
| `src/tools/design_parser.py` | 37 | 1,089 | `src/tools` | parse_design_system |
| `src/tools/factory_snapshot.py` | 50 | 1,844 | `src/tools` | backup_project, restore_project |
| `src/tools/file_ops.py` | 84 | 2,664 | `src/tools` | read_text_file, write_text_file, write_binary_file, scan_directory_for_text, search_in_file |
| `src/tools/generate_context_map.py` | 130 | 4,863 | `src/tools` | generate_compact_map |
| `src/tools/generate_registry.py` | 61 | 2,242 | `src/tools` | generate_registry |
| `src/tools/mcp_search_ingest.py` | 464 | 18,044 | `src/tools` | search_extract_ingest, search_only, extract_url |
| `src/tools/observability-compose.yml` | 8 | 151 | `src/tools` | - |
| `src/tools/onboard_project.py` | 105 | 3,513 | `src/tools` | analyze_project, onboard_projects |
| `src/tools/reasoning/engineer_delegate.py` | 91 | 3,048 | `src/tools` | calculate_dynamic_timeout, flush_model, call_hermes, chunk_text, main |
| `src/tools/start_observability.py` | 11 | 369 | `src/tools` | main |
| `src/tools/validation/stress_test_graph.py` | 266 | 9,653 | `src/tools` | log_test_status, get_graphics_processing_unit_memory_used, run_infinite_loop_test, run_vram_endurance_test, main |
| `src/tools/validation/validate_flux_pipeline.py` | 137 | 4,611 | `src/tools` | log_status, check_nvidia_gpu, check_comfy_user_interface, check_models_presence, main |
| `src/tools/verify_inference_engine.py` | 25 | 760 | `src/tools` | verify |
| `src/tools/vision_bridge.py` | 10 | 418 | `src/tools` | visual_layout_debugger |
| `src/tools/vram_orchestrator.py` | 17 | 567 | `src/tools` | manage_inference_resources |
| `start_dashboard.bat` | 23 | 644 | `root` | - |
| `start_dashboard.sh` | 19 | 518 | `root` | - |
| `structure/DEPENDENCY_GRAPH.md` | 436 | 47,713 | `structure` | - |
| `structure/DIRECTORY_TREE.md` | 542 | 47,508 | `structure` | - |
| `structure/INTERACTIVE_GRAPH_VIEW.html` | 7565 | 206,273 | `structure` | - |
| `structure/MODULE_RELATIONSHIPS.md` | 94 | 6,801 | `structure` | - |
| `structure/README.md` | 43 | 3,358 | `structure` | - |
| `tests/__init__.py` | 1 | 16 | `tests` | - |
| `tests/autonomous_stress_test.py` | 58 | 1,912 | `tests` | run_payload, main |
| `tests/diagnostic/diagnostic_memory_state.py` | 29 | 1,483 | `tests` | check_memory_state |
| `tests/diagnostic/diagnostic_ollama_ping.py` | 20 | 619 | `tests` | ping_ollama |
| `tests/diagnostic/diagnostic_scraper_test.py` | 17 | 671 | `tests` | test_target_acquisition |
| `tests/diagnostic/ingestion_failure_report.txt` | 15 | 1,387 | `tests` | - |
| `tests/diagnostic/inspect_dormant.py` | 41 | 1,564 | `tests` | inspect_pillar |
| `tests/diagnostic/test_count.py` | 20 | 636 | `tests` | test_count |
| `tests/diagnostic/test_queue.json` | 1 | 255 | `tests` | - |
| `tests/diagnostic/test_truncation.py` | 53 | 1,572 | `tests` | main |
| `tests/evals/__init__.py` | 1 | 16 | `tests` | - |
| `tests/evals/golden_dataset.jsonl` | 32 | 10,203 | `tests` | - |
| `tests/evals/run_evals.py` | 333 | 13,231 | `tests` | evaluate_intent, evaluate_security, evaluate_schema, evaluate_quality, evaluate_structured_output_healing, evaluate_prompt_injection_defense |
| `tests/integration/__init__.py` | 1 | 7 | `tests` | - |
| `tests/integration/pulses/dummy_pulse/instagram_caption.txt` | 1 | 7 | `tests` | - |
| `tests/integration/pulses/dummy_pulse/layout.xml` | 1 | 7 | `tests` | - |
| `tests/integration/test_deduplication.py` | 92 | 3,859 | `tests` | test_deduplication |
| `tests/integration/test_harness.py` | 27 | 1,022 | `tests` | MockAgent, TestHarness |
| `tests/integration/test_prompt_compiler.py` | 28 | 1,091 | `tests` | test_compiler |
| `tests/integration/test_pulse_queue.json` | 16 | 529 | `tests` | - |
| `tests/integration/test_substack_publish.py` | 49 | 1,831 | `tests` | run |
| `tests/integration/test_wiki_orchestrator.py` | 42 | 1,526 | `tests` | test_wiki_orchestrator |
| `tests/integration/verify_co_learning.py` | 77 | 2,850 | `tests` | run_verification |
| `tests/integration/verify_dreaming.py` | 93 | 3,719 | `tests` | run_verification |
| `tests/integration/verify_guardrail.py` | 55 | 2,087 | `tests` | run_verification |
| `tests/integration/verify_phase3_seekdb.py` | 30 | 997 | `tests` | main |
| `tests/integration/verify_phase4_sandboxing.py` | 32 | 1,103 | `tests` | main |
| `tests/integration/verify_progressive_disclosure.py` | 49 | 1,778 | `tests` | run_verification |
| `tests/integration/verify_routing_logic.py` | 8 | 186 | `tests` | run_validation |
| `tests/integration/verify_system_integration.py` | 48 | 2,222 | `tests` | mock_graph_query, mock_compliance_audit, run_integration_verification |
| `tests/memory/factory_vectors.json` | 11 | 330 | `tests` | - |
| `tests/memory/trajectory_log.json` | 22 | 859 | `tests` | - |
| `tests/pulses/test_pulse/essay_title.txt` | 1 | 20 | `tests` | - |
| `tests/pulses/test_pulse/substack_essay.md` | 1 | 30 | `tests` | - |
| `tests/qa/test_ai_os_upgrades.py` | 74 | 2,750 | `tests` | DummyAgent, TestAIOSUpgrades |
| `tests/qa/test_chrislabs_upgrades.py` | 55 | 1,954 | `tests` | TestChrisLabsUpgrades |
| `tests/qa/test_wiki_taxonomy_and_linter.py` | 99 | 4,907 | `tests` | TestSecondBrainTaxonomyAndLinter |
| `tests/qa/uat_ingestion.py` | 28 | 990 | `tests` | run_uat |
| `tests/run_stress_test.py` | 52 | 1,763 | `tests` | run_stress_test |
| `tests/scratch/dry_run.py` | 23 | 753 | `tests` | main |
| `tests/scratch/dummy_target.py` | 1 | 5 | `tests` | - |
| `tests/scratch/generate_mock_heavy.py` | 18 | 533 | `tests` | - |
| `tests/scratch/launch_questboardrpg.ps1` | 25 | 889 | `tests` | - |
| `tests/scratch/malicious.py` | 18 | 350 | `tests` | main |
| `tests/scratch/test_clarification.py` | 41 | 1,166 | `tests` | main |
| `tests/scratch/test_context_map.py` | 33 | 889 | `tests` | main |
| `tests/scratch/test_docker_maestro.py` | 26 | 1,080 | `tests` | main |
| `tests/scratch/test_e2e.py` | 80 | 3,196 | `tests` | main |
| `tests/scratch/test_e2e_visual.py` | 61 | 2,103 | `tests` | main |
| `tests/scratch/test_mcp_maestro.py` | 27 | 845 | `tests` | main |
| `tests/scratch/test_phase1.py` | 37 | 1,223 | `tests` | main |
| `tests/scratch/test_phase1_prompt.py` | 26 | 1,045 | `tests` | test_compiler |
| `tests/scratch/test_phase2.py` | 43 | 1,415 | `tests` | main |
| `tests/scratch/test_phase2_otel.py` | 29 | 827 | `tests` | main |
| `tests/scratch/test_phase2_routing.py` | 27 | 882 | `tests` | test_routing |
| `tests/scratch/test_phase3.py` | 36 | 1,121 | `tests` | main |
| `tests/scratch/test_phase3_guardrail.py` | 45 | 1,616 | `tests` | main |
| `tests/scratch/test_phase3_review.py` | 87 | 3,258 | `tests` | test_review |
| `tests/scratch/test_phase4.py` | 35 | 1,040 | `tests` | main |
| `tests/scratch/test_phase4_e2e.py` | 66 | 2,550 | `tests` | e2e_test |
| `tests/scratch/test_phase4_qualitative.py` | 82 | 3,276 | `tests` | main |
| `tests/scratch/test_phase6.py` | 77 | 2,944 | `tests` | main |
| `tests/scratch/test_sandbox.py` | 29 | 1,073 | `tests` | main |
| `tests/scratch/test_symbiotic.py` | 77 | 2,749 | `tests` | main |
| `tests/scratch/update_hermes.py` | 27 | 795 | `tests` | replace_model |
| `tests/scratch/verify_phase1.py` | 20 | 502 | `tests` | verify |
| `tests/src/badmintonzaza/app/src/main/res/layout/activity_main.xml` | 1 | 15 | `tests` | - |
| `tests/src/mock_project/ai_studio_export.json` | 1 | 115 | `tests` | - |
| `tests/src/mock_project/DESIGN.md` | 3 | 61 | `tests` | - |
| `tests/src/zazalaser/src/ComplexArchitecture.tsx` | 1 | 5 | `tests` | - |
| `tests/stress/stress_ingestion.py` | 38 | 1,245 | `tests` | DummyAgent, worker, run_stress |
| `tests/synthetic_fixtures.py` | 129 | 4,005 | `tests` | MockSeekDBClient, MockSeekDBCollection, isolated_synthetic_environment, SyntheticTestCase |
| `tests/test_autonomous_4_phases.py` | 106 | 5,130 | `tests` | TestAutonomous4Phases |
| `tests/test_ingestion_reporting.py` | 42 | 1,608 | `tests` | test_ingestion_reporting |
| `tests/test_node_inspector_and_rsi.py` | 67 | 2,688 | `tests` | TestNodeInspectorAndRSI |
| `tests/test_pillar_analytics.py` | 67 | 2,843 | `tests` | TestKnowledgePillarAnalytics |
| `tests/test_social.py` | 59 | 2,187 | `tests` | - |
| `tests/test_synthetic_harness.py` | 41 | 1,284 | `tests` | TestSyntheticScaffolding |
| `tests/test_unified_pillar_evolution.py` | 87 | 4,271 | `tests` | TestUnifiedPillarEvolution |
| `tests/test_worktree_swarm_manager.py` | 68 | 2,515 | `tests` | TestWorktreeSwarmManager |
| `tools/post_pulses.py` | 60 | 2,225 | `tools` | publish_with_retry, publish_content |
| `tools/repl_primitive.py` | 45 | 1,267 | `tools` | run_python_repl, run_bash_primitive |
| `tools/trigger_live.py` | 55 | 2,381 | `tools` | - |
| `tools/verify_logic.py` | 59 | 2,049 | `tools` | - |
| `workspace_cleanup_audit.log` | 0 | 0 | `root` | - |