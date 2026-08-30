# Project Dependency Graph & Relationship Topology

This document provides the complete graph topology, subsystem Mermaid flowcharts, and the full directional adjacency table for all **332 determined relationships** across `my-personal-agent` (**Antigravity AI OS / RGOGC Meta-Orchestrator**).

---

## 1. Subsystem Architecture Flowcharts

### A. RGOGC Multi-Agent Swarm & Engine Topology
```mermaid
graph TD
    A["src/core/engine/worktree_swarm_manager.py"] --> B["src/core/engine/harness.py"]
    A --> C["src/core/engine/sync_engine.py"]
    B --> D["src/core/routing/execution_guardrail.py"]
    B --> E["src/core/routing/hybrid_graph_retriever.py"]
    E --> F[".understand-anything/knowledge-graph.json"]
    E --> G["knowledge_vault/02_wiki_pages/"]
    B --> H["src/core/utils/grounding_validator.py"]
    D --> I["src/core/routing/quarantine_sanitizer.py"]
```

### B. Dark Factory & Content Publishing Pipeline
```mermaid
graph TD
    F1["src/factory/dark_factory_orchestrator.py"] --> F2["src/factory/mcp_server.py"]
    F1 --> F3["src/factory/factory_queue.json"]
    F2 --> F4["src/core/services/publish_service.py"]
    F4 --> F5["pulses/ (staged pulse artifacts)"]
    F4 --> F6[".github/workflows/social_media_publisher.yml"]
    F1 --> F7["src/core/pulse/daddylearns_pulse.py"]
    F7 --> F8["src/core/pulse/deduplication_log.json"]
    F7 --> F9["scripts/download_models.py"]
```

### C. Command Center & Distribution Infrastructure
```mermaid
graph TD
    D1["src/dashboard/server.py"] --> D2["src/dashboard/launcher.py"]
    D1 --> D3["src/dashboard/static/index.html"]
    D1 --> D4[".claude/config.json"]
    D1 --> D5["knowledge_vault/02_wiki_pages/"]
    S1["setup.bat / setup.sh"] --> S2["requirements.txt"]
    S1 --> S3[".env.example -> .env"]
    S1 --> S4["tests/evals/run_evals.py"]
    EXP["scripts/export_clean_template.py"] --> ZIP["antigravity-ai-os-template.zip"]
```

---

## 2. Complete Directional Adjacency Table

| Edge # | Source Component | Relationship Type | Target Component / Module | Relationship Label |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `.claude/config.json` | `references` | `.claude/agents/coder_backend.md` | references coder_backend.md |
| 2 | `.claude/config.json` | `references` | `.claude/agents/coder_frontend.md` | references coder_frontend.md |
| 3 | `.claude/config.json` | `references` | `.claude/agents/context_architect.md` | references context_architect.md |
| 4 | `.claude/config.json` | `references` | `.claude/agents/planner.md` | references planner.md |
| 5 | `.claude/config.json` | `references` | `.claude/agents/publisher_ops.md` | references publisher_ops.md |
| 6 | `.claude/config.json` | `references` | `.claude/agents/supervisor.md` | references supervisor.md |
| 7 | `.claude/config.json` | `references` | `.claude/agents/validator_qa.md` | references validator_qa.md |
| 8 | `.claude/config.json` | `references` | `memory/factory_vectors.json` | references factory_vectors.json |
| 9 | `.claude/config.json` | `references` | `src/core/tools/build_knowledge_graph.py` | references build_knowledge_graph.py |
| 10 | `.claude/config.json` | `references` | `tests/autonomous_stress_test.py` | references autonomous_stress_test.py |
| 11 | `.claude/config.json` | `references` | `tests/evals/run_evals.py` | references run_evals.py |
| 12 | `.claude/config.json` | `references` | `tests/run_stress_test.py` | references run_stress_test.py |
| 13 | `.claude/config.json` | `references` | `tests/test_pillar_analytics.py` | references test_pillar_analytics.py |
| 14 | `.claude/config.json` | `references` | `tests/test_social.py` | references test_social.py |
| 15 | `CLAUDE.md` | `references` | `.claude/config.json` | references config.json |
| 16 | `CLAUDE.md` | `references` | `.understand-anything/knowledge-graph.json` | references knowledge-graph.json |
| 17 | `CLAUDE.md` | `references` | `docs/Master_Guide.md` | references Master_Guide.md |
| 18 | `CLAUDE.md` | `references` | `memory/analytics_cache.json` | references analytics_cache.json |
| 19 | `CLAUDE.md` | `references` | `src/core/engine/worktree_swarm_manager.py` | references worktree_swarm_manager.py |
| 20 | `CLAUDE.md` | `references` | `src/core/pulse/daddylearns_pulse.py` | references daddylearns_pulse.py |
| 21 | `CLAUDE.md` | `references` | `src/core/pulse/deduplication_log.json` | references deduplication_log.json |
| 22 | `CLAUDE.md` | `references` | `src/core/routing/execution_guardrail.py` | references execution_guardrail.py |
| 23 | `CLAUDE.md` | `references` | `src/core/routing/hybrid_graph_retriever.py` | references hybrid_graph_retriever.py |
| 24 | `CLAUDE.md` | `references` | `src/core/routing/quarantine_sanitizer.py` | references quarantine_sanitizer.py |
| 25 | `CLAUDE.md` | `references` | `src/core/services/publish_service.py` | references publish_service.py |
| 26 | `CLAUDE.md` | `references` | `src/core/tools/build_knowledge_graph.py` | references build_knowledge_graph.py |
| 27 | `CLAUDE.md` | `references` | `src/core/utils/grounding_validator.py` | references grounding_validator.py |
| 28 | `CLAUDE.md` | `references` | `src/dashboard/launcher.py` | references launcher.py |
| 29 | `CLAUDE.md` | `references` | `src/dashboard/server.py` | references server.py |
| 30 | `CLAUDE.md` | `references` | `src/factory/factory_queue.json` | references factory_queue.json |
| 31 | `CLAUDE.md` | `references` | `src/factory/mcp_server.py` | references mcp_server.py |
| 32 | `CLAUDE.md` | `references` | `src/factory/schema_definitions.py` | references schema_definitions.py |
| 33 | `CLAUDE.md` | `references` | `src/memory/wiki_maintainer.py` | references wiki_maintainer.py |
| 34 | `CLAUDE.md` | `references` | `tests/evals/golden_dataset.jsonl` | references golden_dataset.jsonl |
| 35 | `CLAUDE.md` | `references` | `tests/evals/run_evals.py` | references run_evals.py |
| 36 | `CLAUDE.md` | `references` | `tests/synthetic_fixtures.py` | references synthetic_fixtures.py |
| 37 | `CLAUDE.md` | `references` | `tests/test_autonomous_4_phases.py` | references test_autonomous_4_phases.py |
| 38 | `CLAUDE.md` | `references` | `tests/test_pillar_analytics.py` | references test_pillar_analytics.py |
| 39 | `CLAUDE.md` | `references` | `tests/test_social.py` | references test_social.py |
| 40 | `CLAUDE.md` | `references` | `tests/test_synthetic_harness.py` | references test_synthetic_harness.py |
| 41 | `CLAUDE.md` | `references` | `tests/test_unified_pillar_evolution.py` | references test_unified_pillar_evolution.py |
| 42 | `CLAUDE.md` | `references` | `tests/test_worktree_swarm_manager.py` | references test_worktree_swarm_manager.py |
| 43 | `pyproject.toml` | `references` | `README.md` | references README.md |
| 44 | `README.md` | `references` | `docs/Master_Guide.md` | references Master_Guide.md |
| 45 | `README.md` | `references` | `start_dashboard.bat` | references start_dashboard.bat |
| 46 | `scripts/daily_research_swarm.py` | `imports` | `scripts/run_pending_ingestions.py` | imports run_pending_ingestions.py |
| 47 | `scripts/daily_research_swarm.py` | `imports` | `src/core/pulse/daddylearns_pulse.py` | imports daddylearns_pulse.py |
| 48 | `scripts/daily_research_swarm.py` | `imports` | `src/factory/dark_factory_orchestrator.py` | imports dark_factory_orchestrator.py |
| 49 | `scripts/daily_research_swarm.py` | `imports` | `tests/evals/run_evals.py` | imports run_evals.py |
| 50 | `scripts/run_production_harness.py` | `imports` | `src/core/config/prompt_contract_validator.py` | imports prompt_contract_validator.py |
| 51 | `scripts/run_production_harness.py` | `imports` | `src/core/routing/hardware_optimized_context_manager.py` | imports hardware_optimized_context_manager.py |
| 52 | `scripts/run_production_harness.py` | `imports` | `src/core/engine/autonomous_execution_sandbox.py` | imports autonomous_execution_sandbox.py |
| 53 | `scripts/run_production_harness.py` | `imports` | `src/core/engine/multi_tier_feedback_loop.py` | imports multi_tier_feedback_loop.py |
| 54 | `scripts/run_production_harness.py` | `imports` | `src/core/graph/resilient_orchestrator.py` | imports resilient_orchestrator.py |
| 55 | `scripts/run_production_harness.py` | `imports` | `src/core/engine/preflight_harness_validator.py` | imports preflight_harness_validator.py |
| 56 | `scripts/run_publisher_queue.py` | `imports` | `src/factory/dark_factory_orchestrator.py` | imports dark_factory_orchestrator.py |
| 57 | `scripts/validate_end_to_end_pipeline.py` | `imports` | `src/memory/ingestion/agents/gateway_agent.py` | imports gateway_agent.py |
| 58 | `scripts/validate_end_to_end_pipeline.py` | `imports` | `src/core/engine/harness.py` | imports harness.py |
| 59 | `scripts/validate_end_to_end_pipeline.py` | `imports` | `src/core/engine/os_data_layer.py` | imports os_data_layer.py |
| 60 | `scripts/validate_end_to_end_pipeline.py` | `imports` | `src/core/engine/preflight_harness_validator.py` | imports preflight_harness_validator.py |
| 61 | `scripts/validate_end_to_end_pipeline.py` | `imports` | `src/core/engine/protocol.py` | imports protocol.py |
| 62 | `setup.bat` | `references` | `.env` | references .env |
| 63 | `setup.bat` | `references` | `.env.example` | references .env.example |
| 64 | `setup.bat` | `references` | `requirements.txt` | references requirements.txt |
| 65 | `setup.bat` | `references` | `start_dashboard.bat` | references start_dashboard.bat |
| 66 | `setup.sh` | `references` | `.env` | references .env |
| 67 | `setup.sh` | `references` | `.env.example` | references .env.example |
| 68 | `setup.sh` | `references` | `memory/factory_vectors.json` | references factory_vectors.json |
| 69 | `setup.sh` | `references` | `requirements.txt` | references requirements.txt |
| 70 | `setup.sh` | `references` | `src/core/engine/sync_engine.py` | references sync_engine.py |
| 71 | `setup.sh` | `references` | `src/dashboard/launcher.py` | references launcher.py |
| 72 | `setup.sh` | `references` | `tests/evals/run_evals.py` | references run_evals.py |
| 73 | `src/core/engine/bootstrap_hermes.ps1` | `calls` | `src/core/engine/sync_engine.py` | calls sync_engine.py |
| 74 | `src/core/engine/dreaming_job.py` | `imports` | `src/factory/vector_memory.py` | imports vector_memory.py |
| 75 | `src/core/engine/dreaming_job.py` | `imports` | `src/tools/file_ops.py` | imports file_ops.py |
| 76 | `src/core/engine/dreaming_job.py` | `imports` | `src/core/engine/os_data_layer.py` | imports os_data_layer.py |
| 77 | `src/core/engine/eval_flywheel.py` | `imports` | `src/core/routing/hybrid_graph_retriever.py` | imports hybrid_graph_retriever.py |
| 78 | `src/core/engine/eval_flywheel.py` | `imports` | `src/core/utils/grounding_validator.py` | imports grounding_validator.py |
| 79 | `src/core/engine/harness.py` | `imports` | `src/core/engine/protocol.py` | imports protocol.py |
| 80 | `src/core/engine/harness.py` | `imports` | `src/core/engine/eval_flywheel.py` | imports eval_flywheel.py |
| 81 | `src/core/engine/meta_harness.py` | `imports` | `tests/evals/run_evals.py` | imports run_evals.py |
| 82 | `src/core/engine/meta_harness.py` | `imports` | `src/core/engine/eval_flywheel.py` | imports eval_flywheel.py |
| 83 | `src/core/engine/sandbox_validator.py` | `imports` | `src/tools/file_ops.py` | imports file_ops.py |
| 84 | `src/core/engine/scheduler_daemon.py` | `imports` | `scripts/daily_research_swarm.py` | imports daily_research_swarm.py |
| 85 | `src/core/engine/scheduler_daemon.py` | `imports` | `tests/evals/run_evals.py` | imports run_evals.py |
| 86 | `src/core/engine/sync_engine.py` | `imports` | `src/core/config/prompt_contract_validator.py` | imports prompt_contract_validator.py |
| 87 | `src/core/engine/sync_engine.py` | `imports` | `src/core/engine/preflight_harness_validator.py` | imports preflight_harness_validator.py |
| 88 | `src/core/engine/sync_engine.py` | `imports` | `src/core/routing/hybrid_graph_retriever.py` | imports hybrid_graph_retriever.py |
| 89 | `src/core/engine/sync_engine.py` | `imports` | `src/dashboard/server.py` | imports server.py |
| 90 | `src/core/engine/sync_engine.py` | `imports` | `src/core/utils/grounding_validator.py` | imports grounding_validator.py |
| 91 | `src/core/engine/sync_engine.py` | `imports` | `src/core/tools/build_knowledge_graph.py` | imports build_knowledge_graph.py |
| 92 | `src/core/engine/sync_engine.py` | `imports` | `src/core/services/directory_observer.py` | imports directory_observer.py |
| 93 | `src/core/engine/sync_engine.py` | `imports` | `src/memory/wiki_maintainer.py` | imports wiki_maintainer.py |
| 94 | `src/core/engine/sync_engine.py` | `calls` | `src/memory/ingestion/ingest.py` | calls ingest.py |
| 95 | `src/core/graph/__init__.py` | `imports` | `src/core/graph/art_director_node.py` | imports art_director_node.py |
| 96 | `src/core/graph/__init__.py` | `imports` | `src/core/graph/communicator_node.py` | imports communicator_node.py |
| 97 | `src/core/graph/__init__.py` | `imports` | `src/core/graph/critic_node.py` | imports critic_node.py |
| 98 | `src/core/graph/__init__.py` | `imports` | `src/core/graph/director_node.py` | imports director_node.py |
| 99 | `src/core/graph/__init__.py` | `imports` | `src/core/graph/state.py` | imports state.py |
| 100 | `src/core/graph/art_director_node.py` | `imports` | `src/core/graph/state.py` | imports state.py |
| 101 | `src/core/graph/art_director_node.py` | `imports` | `src/core/graph/utils.py` | imports utils.py |
| 102 | `src/core/graph/communicator_node.py` | `imports` | `src/core/graph/state.py` | imports state.py |
| 103 | `src/core/graph/communicator_node.py` | `imports` | `src/core/graph/utils.py` | imports utils.py |
| 104 | `src/core/graph/critic_node.py` | `imports` | `src/core/graph/state.py` | imports state.py |
| 105 | `src/core/graph/critic_node.py` | `imports` | `src/core/graph/utils.py` | imports utils.py |
| 106 | `src/core/graph/director_node.py` | `imports` | `src/core/graph/state.py` | imports state.py |
| 107 | `src/core/graph/director_node.py` | `imports` | `src/core/graph/utils.py` | imports utils.py |
| 108 | `src/core/graph/generator_node.py` | `imports` | `src/core/graph/state.py` | imports state.py |
| 109 | `src/core/graph/generator_node.py` | `imports` | `src/core/graph/utils.py` | imports utils.py |
| 110 | `src/core/graph/memory_compression_node.py` | `imports` | `src/core/graph/state.py` | imports state.py |
| 111 | `src/core/graph/memory_compression_node.py` | `imports` | `src/core/graph/utils.py` | imports utils.py |
| 112 | `src/core/graph/memory_compression_node.py` | `imports` | `src/core/mcp/seekdb_server.py` | imports seekdb_server.py |
| 113 | `src/core/graph/visual_evaluator_node.py` | `imports` | `src/core/graph/state.py` | imports state.py |
| 114 | `src/core/graph/visual_evaluator_node.py` | `imports` | `src/core/graph/utils.py` | imports utils.py |
| 115 | `src/core/graph/workflow.py` | `imports` | `src/core/graph/art_director_node.py` | imports art_director_node.py |
| 116 | `src/core/graph/workflow.py` | `imports` | `src/core/graph/communicator_node.py` | imports communicator_node.py |
| 117 | `src/core/graph/workflow.py` | `imports` | `src/core/graph/critic_node.py` | imports critic_node.py |
| 118 | `src/core/graph/workflow.py` | `imports` | `src/core/graph/director_node.py` | imports director_node.py |
| 119 | `src/core/graph/workflow.py` | `imports` | `src/core/graph/memory_compression_node.py` | imports memory_compression_node.py |
| 120 | `src/core/graph/workflow.py` | `imports` | `src/core/graph/state.py` | imports state.py |
| 121 | `src/core/graph/workflow.py` | `imports` | `src/core/graph/utils.py` | imports utils.py |
| 122 | `src/core/graph/workflow.py` | `imports` | `src/core/mcp/comfyui_server.py` | imports comfyui_server.py |
| 123 | `src/core/graph/workflow.py` | `imports` | `src/core/mcp/seekdb_server.py` | imports seekdb_server.py |
| 124 | `src/core/pulse/daddylearns_pulse.py` | `imports` | `src/core/utils/metrics.py` | imports metrics.py |
| 125 | `src/core/pulse/daddylearns_pulse.py` | `imports` | `src/core/utils/guardrails.py` | imports guardrails.py |
| 126 | `src/core/pulse/daddylearns_pulse.py` | `imports` | `src/core/pulse/media_ops.py` | imports media_ops.py |
| 127 | `src/core/pulse/daddylearns_pulse.py` | `imports` | `src/core/pulse/vram_orchestrator.py` | imports vram_orchestrator.py |
| 128 | `src/core/pulse/daddylearns_pulse.py` | `imports` | `src/core/utils/grounding_validator.py` | imports grounding_validator.py |
| 129 | `src/core/pulse/daddylearns_pulse.py` | `imports` | `src/dashboard/server.py` | imports server.py |
| 130 | `src/core/pulse/factory_scheduler.py` | `imports` | `src/core/services/handoff_orchestrator.py` | imports handoff_orchestrator.py |
| 131 | `src/core/pulse/memtrain_validator.py` | `imports` | `src/core/utils/ollama_client.py` | imports ollama_client.py |
| 132 | `src/core/pulse/orchestrator.py` | `imports` | `src/core/utils/ollama_client.py` | imports ollama_client.py |
| 133 | `src/core/pulse/orchestrator.py` | `imports` | `src/core/pulse/researcher.py` | imports researcher.py |
| 134 | `src/core/pulse/orchestrator.py` | `imports` | `src/core/pulse/planner.py` | imports planner.py |
| 135 | `src/core/pulse/orchestrator.py` | `imports` | `src/core/pulse/forensics_triage.py` | imports forensics_triage.py |
| 136 | `src/core/pulse/orchestrator.py` | `imports` | `src/core/config/settings.py` | imports settings.py |
| 137 | `src/core/pulse/refactor_pipeline.py` | `imports` | `src/core/utils/ollama_client.py` | imports ollama_client.py |
| 138 | `src/core/pulse/refactor_pipeline.py` | `imports` | `src/core/config/settings.py` | imports settings.py |
| 139 | `src/core/pulse/researcher.py` | `imports` | `src/core/utils/ollama_client.py` | imports ollama_client.py |
| 140 | `src/core/pulse/researcher.py` | `imports` | `src/core/config/settings.py` | imports settings.py |
| 141 | `src/core/pulse/tldr_tech_scout.py` | `imports` | `src/core/services/directory_observer.py` | imports directory_observer.py |
| 142 | `src/core/routing/execution_guardrail.py` | `imports` | `src/core/routing/quarantine_sanitizer.py` | imports quarantine_sanitizer.py |
| 143 | `src/core/routing/intent_router.py` | `imports` | `src/core/utils/ollama_client.py` | imports ollama_client.py |
| 144 | `src/core/routing/intent_router.py` | `imports` | `src/core/config/settings.py` | imports settings.py |
| 145 | `src/core/routing/intent_router.py` | `imports` | `src/factory/vector_memory.py` | imports vector_memory.py |
| 146 | `src/core/routing/intent_router.py` | `imports` | `src/core/services/handoff_orchestrator.py` | imports handoff_orchestrator.py |
| 147 | `src/core/routing/intent_router.py` | `calls` | `src/tools/file_ops.py` | calls file_ops.py |
| 148 | `src/core/routing/knowledge_retrieval.py` | `imports` | `src/core/utils/ollama_client.py` | imports ollama_client.py |
| 149 | `src/core/services/agent_harness.py` | `imports` | `src/core/services/context_compressor.py` | imports context_compressor.py |
| 150 | `src/core/services/agent_harness.py` | `imports` | `src/core/services/guardrail_controller.py` | imports guardrail_controller.py |
| 151 | `src/core/services/agent_harness.py` | `imports` | `src/core/services/handoff_orchestrator.py` | imports handoff_orchestrator.py |
| 152 | `src/core/services/agent_harness.py` | `imports` | `src/core/services/inference_service.py` | imports inference_service.py |
| 153 | `src/core/services/agent_harness.py` | `imports` | `src/core/services/verification_interceptor.py` | imports verification_interceptor.py |
| 154 | `src/core/services/agent_harness.py` | `imports` | `src/core/utils/hygiene_filter.py` | imports hygiene_filter.py |
| 155 | `src/core/services/agent_harness.py` | `imports` | `src/core/config/settings.py` | imports settings.py |
| 156 | `src/core/services/browser_service.py` | `imports` | `src/core/utils/hygiene_filter.py` | imports hygiene_filter.py |
| 157 | `src/core/services/context_compressor.py` | `imports` | `src/core/utils/hygiene_filter.py` | imports hygiene_filter.py |
| 158 | `src/core/services/guardrail_controller.py` | `imports` | `src/core/utils/hygiene_filter.py` | imports hygiene_filter.py |
| 159 | `src/core/services/handoff_orchestrator.py` | `imports` | `src/core/services/inference_service.py` | imports inference_service.py |
| 160 | `src/core/services/handoff_orchestrator.py` | `imports` | `src/core/utils/hygiene_filter.py` | imports hygiene_filter.py |
| 161 | `src/core/services/handoff_orchestrator.py` | `imports` | `src/core/config/settings.py` | imports settings.py |
| 162 | `src/core/services/handoff_orchestrator.py` | `imports` | `src/core/utils/ollama_client.py` | imports ollama_client.py |
| 163 | `src/core/services/inference_service.py` | `imports` | `src/core/mcp/seekdb_server.py` | imports seekdb_server.py |
| 164 | `src/core/services/inference_service.py` | `imports` | `src/core/utils/hygiene_filter.py` | imports hygiene_filter.py |
| 165 | `src/core/services/inference_service.py` | `imports` | `src/core/utils/ollama_client.py` | imports ollama_client.py |
| 166 | `src/core/services/inference_service.py` | `imports` | `src/core/config/settings.py` | imports settings.py |
| 167 | `src/core/services/repository_auditor.py` | `imports` | `src/core/config/settings.py` | imports settings.py |
| 168 | `src/core/services/search_service.py` | `imports` | `src/core/utils/hygiene_filter.py` | imports hygiene_filter.py |
| 169 | `src/core/services/trajectory_logger.py` | `imports` | `src/tools/file_ops.py` | imports file_ops.py |
| 170 | `src/core/services/verification_interceptor.py` | `imports` | `src/core/services/inference_service.py` | imports inference_service.py |
| 171 | `src/core/services/verification_interceptor.py` | `imports` | `src/core/utils/hygiene_filter.py` | imports hygiene_filter.py |
| 172 | `src/core/services/verification_interceptor.py` | `imports` | `src/core/config/settings.py` | imports settings.py |
| 173 | `src/core/services/verification_interceptor.py` | `imports` | `src/core/utils/structured_output_healer.py` | imports structured_output_healer.py |
| 174 | `src/core/services/verification_interceptor.py` | `imports` | `src/factory/schema_definitions.py` | imports schema_definitions.py |
| 175 | `src/dashboard/launcher.py` | `imports` | `src/core/engine/os_data_layer.py` | imports os_data_layer.py |
| 176 | `src/dashboard/server.py` | `imports` | `src/core/config/prompt_contract_validator.py` | imports prompt_contract_validator.py |
| 177 | `src/dashboard/server.py` | `imports` | `src/core/routing/hardware_optimized_context_manager.py` | imports hardware_optimized_context_manager.py |
| 178 | `src/dashboard/server.py` | `imports` | `src/core/engine/autonomous_execution_sandbox.py` | imports autonomous_execution_sandbox.py |
| 179 | `src/dashboard/server.py` | `imports` | `src/core/engine/multi_tier_feedback_loop.py` | imports multi_tier_feedback_loop.py |
| 180 | `src/dashboard/server.py` | `imports` | `src/core/graph/resilient_orchestrator.py` | imports resilient_orchestrator.py |
| 181 | `src/dashboard/server.py` | `imports` | `src/core/engine/preflight_harness_validator.py` | imports preflight_harness_validator.py |
| 182 | `src/dashboard/server.py` | `imports` | `src/core/engine/os_data_layer.py` | imports os_data_layer.py |
| 183 | `src/dashboard/server.py` | `imports` | `src/core/engine/eval_flywheel.py` | imports eval_flywheel.py |
| 184 | `src/dashboard/server.py` | `imports` | `tests/evals/run_evals.py` | imports run_evals.py |
| 185 | `src/dashboard/server.py` | `imports` | `src/core/routing/intent_router.py` | imports intent_router.py |
| 186 | `src/dashboard/server.py` | `imports` | `src/core/engine/worktree_swarm_manager.py` | imports worktree_swarm_manager.py |
| 187 | `src/dashboard/server.py` | `imports` | `src/core/services/directory_observer.py` | imports directory_observer.py |
| 188 | `src/dashboard/server.py` | `imports` | `src/core/routing/hybrid_graph_retriever.py` | imports hybrid_graph_retriever.py |
| 189 | `src/dashboard/server.py` | `imports` | `src/core/utils/grounding_validator.py` | imports grounding_validator.py |
| 190 | `src/dashboard/server.py` | `imports` | `src/core/routing/quarantine_sanitizer.py` | imports quarantine_sanitizer.py |
| 191 | `src/dashboard/server.py` | `imports` | `src/memory/wiki_maintainer.py` | imports wiki_maintainer.py |
| 192 | `src/dashboard/server.py` | `imports` | `src/factory/dark_factory_orchestrator.py` | imports dark_factory_orchestrator.py |
| 193 | `src/dashboard/server.py` | `imports` | `src/core/pulse/daddylearns_pulse.py` | imports daddylearns_pulse.py |
| 194 | `src/dashboard/server.py` | `imports` | `scripts/run_pending_ingestions.py` | imports run_pending_ingestions.py |
| 195 | `src/dashboard/server.py` | `imports` | `src/factory/publisher_matrix.py` | imports publisher_matrix.py |
| 196 | `src/dashboard/server.py` | `imports` | `src/core/engine/scheduler_daemon.py` | imports scheduler_daemon.py |
| 197 | `src/factory/agents/coder_agent.py` | `imports` | `src/core/engine/protocol.py` | imports protocol.py |
| 198 | `src/factory/agents/context_agent.py` | `imports` | `src/core/engine/protocol.py` | imports protocol.py |
| 199 | `src/factory/agents/context_agent.py` | `imports` | `src/core/routing/hybrid_graph_retriever.py` | imports hybrid_graph_retriever.py |
| 200 | `src/factory/agents/planner_agent.py` | `imports` | `src/core/engine/protocol.py` | imports protocol.py |
| 201 | `src/factory/agents/publisher_agent.py` | `imports` | `src/core/engine/protocol.py` | imports protocol.py |
| 202 | `src/factory/agents/validator_agent.py` | `imports` | `src/core/engine/protocol.py` | imports protocol.py |
| 203 | `src/factory/dark_factory_orchestrator.py` | `imports` | `src/factory/mcp_server.py` | imports mcp_server.py |
| 204 | `src/factory/mcp_server.py` | `imports` | `src/factory/validation_gates.py` | imports validation_gates.py |
| 205 | `src/factory/mcp_server.py` | `imports` | `src/factory/vector_memory.py` | imports vector_memory.py |
| 206 | `src/factory/mcp_server.py` | `imports` | `src/tools/ai_studio_parser.py` | imports ai_studio_parser.py |
| 207 | `src/factory/mcp_server.py` | `imports` | `src/tools/design_parser.py` | imports design_parser.py |
| 208 | `src/factory/mcp_server.py` | `imports` | `src/tools/factory_snapshot.py` | imports factory_snapshot.py |
| 209 | `src/factory/mcp_server.py` | `imports` | `src/tools/generate_context_map.py` | imports generate_context_map.py |
| 210 | `src/factory/mcp_server.py` | `imports` | `src/tools/vision_bridge.py` | imports vision_bridge.py |
| 211 | `src/factory/mcp_server.py` | `imports` | `src/tools/vram_orchestrator.py` | imports vram_orchestrator.py |
| 212 | `src/factory/mcp_server.py` | `imports` | `src/core/services/publish_service.py` | imports publish_service.py |
| 213 | `src/factory/prompt_compiler.py` | `imports` | `src/tools/generate_context_map.py` | imports generate_context_map.py |
| 214 | `src/factory/validation_gates.py` | `imports` | `src/factory/schema_definitions.py` | imports schema_definitions.py |
| 215 | `src/factory/vector_memory.py` | `imports` | `src/core/mcp/seekdb_server.py` | imports seekdb_server.py |
| 216 | `src/memory/ingestion/agentpedia_ingest.py` | `imports` | `src/memory/ingestion/agents/scraper_agent.py` | imports scraper_agent.py |
| 217 | `src/memory/ingestion/agentpedia_ingest.py` | `imports` | `src/memory/ingestion/agents/filter_agent.py` | imports filter_agent.py |
| 218 | `src/memory/ingestion/agents/command_agent.py` | `imports` | `src/core/engine/protocol.py` | imports protocol.py |
| 219 | `src/memory/ingestion/agents/command_agent.py` | `imports` | `src/core/utils/ollama_client.py` | imports ollama_client.py |
| 220 | `src/memory/ingestion/agents/documentation_agent.py` | `imports` | `src/core/engine/protocol.py` | imports protocol.py |
| 221 | `src/memory/ingestion/agents/evaluator.py` | `imports` | `src/core/utils/ollama_client.py` | imports ollama_client.py |
| 222 | `src/memory/ingestion/agents/evaluator.py` | `imports` | `src/core/engine/protocol.py` | imports protocol.py |
| 223 | `src/memory/ingestion/agents/filter_agent.py` | `imports` | `src/core/utils/ollama_client.py` | imports ollama_client.py |
| 224 | `src/memory/ingestion/agents/gateway_agent.py` | `imports` | `src/core/engine/protocol.py` | imports protocol.py |
| 225 | `src/memory/ingestion/agents/gateway_agent.py` | `imports` | `src/core/utils/ollama_client.py` | imports ollama_client.py |
| 226 | `src/memory/ingestion/agents/gateway_agent.py` | `imports` | `src/core/routing/quarantine_sanitizer.py` | imports quarantine_sanitizer.py |
| 227 | `src/memory/ingestion/agents/graph_engineer.py` | `imports` | `src/core/utils/ollama_client.py` | imports ollama_client.py |
| 228 | `src/memory/ingestion/agents/graph_engineer.py` | `imports` | `src/core/engine/protocol.py` | imports protocol.py |
| 229 | `src/memory/ingestion/agents/judge_agent.py` | `imports` | `src/core/engine/protocol.py` | imports protocol.py |
| 230 | `src/memory/ingestion/agents/judge_agent.py` | `imports` | `src/core/utils/ollama_client.py` | imports ollama_client.py |
| 231 | `src/memory/ingestion/agents/map_reduce.py` | `imports` | `src/core/engine/protocol.py` | imports protocol.py |
| 232 | `src/memory/ingestion/agents/map_reduce.py` | `imports` | `src/core/utils/ollama_client.py` | imports ollama_client.py |
| 233 | `src/memory/ingestion/agents/storage_agent.py` | `imports` | `src/core/engine/protocol.py` | imports protocol.py |
| 234 | `src/memory/ingestion/agents/storage_agent.py` | `imports` | `src/memory/ingestion/wiki_engine.py` | imports wiki_engine.py |
| 235 | `src/memory/ingestion/agents/synthesizer.py` | `imports` | `src/core/utils/ollama_client.py` | imports ollama_client.py |
| 236 | `src/memory/ingestion/agents/synthesizer.py` | `imports` | `src/core/engine/protocol.py` | imports protocol.py |
| 237 | `src/memory/ingestion/agents/wiki_agent.py` | `imports` | `src/core/engine/protocol.py` | imports protocol.py |
| 238 | `src/memory/ingestion/agents/wiki_agent.py` | `imports` | `src/memory/ingestion/wiki_engine.py` | imports wiki_engine.py |
| 239 | `src/memory/ingestion/agents/wiki_merge.py` | `imports` | `src/core/utils/ollama_client.py` | imports ollama_client.py |
| 240 | `src/memory/ingestion/agents/wiki_topic.py` | `imports` | `src/core/utils/ollama_client.py` | imports ollama_client.py |
| 241 | `src/memory/ingestion/ingest.py` | `imports` | `src/memory/ingestion/orchestrator.py` | imports orchestrator.py |
| 242 | `src/memory/ingestion/orchestrator.py` | `imports` | `src/core/engine/harness.py` | imports harness.py |
| 243 | `src/memory/ingestion/orchestrator.py` | `imports` | `src/memory/ingestion/agents/map_reduce.py` | imports map_reduce.py |
| 244 | `src/memory/ingestion/orchestrator.py` | `imports` | `src/memory/ingestion/agents/evaluator.py` | imports evaluator.py |
| 245 | `src/memory/ingestion/orchestrator.py` | `imports` | `src/memory/ingestion/agents/synthesizer.py` | imports synthesizer.py |
| 246 | `src/memory/ingestion/orchestrator.py` | `imports` | `src/memory/ingestion/agents/graph_engineer.py` | imports graph_engineer.py |
| 247 | `src/memory/ingestion/orchestrator.py` | `imports` | `src/memory/ingestion/agents/storage_agent.py` | imports storage_agent.py |
| 248 | `src/memory/ingestion/orchestrator.py` | `imports` | `src/memory/ingestion/agents/judge_agent.py` | imports judge_agent.py |
| 249 | `src/memory/ingestion/orchestrator.py` | `imports` | `src/memory/ingestion/agents/wiki_agent.py` | imports wiki_agent.py |
| 250 | `src/memory/ingestion/orchestrator.py` | `imports` | `src/memory/ingestion/agents/documentation_agent.py` | imports documentation_agent.py |
| 251 | `src/memory/ingestion/orchestrator.py` | `imports` | `src/memory/ingestion/agents/gateway_agent.py` | imports gateway_agent.py |
| 252 | `src/memory/ingestion/orchestrator.py` | `imports` | `src/memory/ingestion/agents/command_agent.py` | imports command_agent.py |
| 253 | `src/memory/ingestion/wiki_engine.py` | `imports` | `src/memory/ingestion/agents/wiki_topic.py` | imports wiki_topic.py |
| 254 | `src/memory/ingestion/wiki_engine.py` | `imports` | `src/memory/ingestion/agents/wiki_merge.py` | imports wiki_merge.py |
| 255 | `src/tools/mcp_search_ingest.py` | `imports` | `src/core/services/agent_harness.py` | imports agent_harness.py |
| 256 | `src/tools/mcp_search_ingest.py` | `imports` | `src/core/services/browser_service.py` | imports browser_service.py |
| 257 | `src/tools/mcp_search_ingest.py` | `imports` | `src/core/services/inference_service.py` | imports inference_service.py |
| 258 | `src/tools/mcp_search_ingest.py` | `imports` | `src/core/services/search_service.py` | imports search_service.py |
| 259 | `src/tools/mcp_search_ingest.py` | `imports` | `src/core/utils/hygiene_filter.py` | imports hygiene_filter.py |
| 260 | `src/tools/mcp_search_ingest.py` | `imports` | `src/core/config/settings.py` | imports settings.py |
| 261 | `src/tools/validation/stress_test_graph.py` | `imports` | `src/core/graph/utils.py` | imports utils.py |
| 262 | `src/tools/validation/stress_test_graph.py` | `imports` | `src/core/graph/workflow.py` | imports workflow.py |
| 263 | `tests/diagnostic/inspect_dormant.py` | `imports` | `src/core/mcp/seekdb_server.py` | imports seekdb_server.py |
| 264 | `tests/diagnostic/test_count.py` | `imports` | `src/core/mcp/seekdb_server.py` | imports seekdb_server.py |
| 265 | `tests/diagnostic/test_truncation.py` | `imports` | `src/core/mcp/seekdb_server.py` | imports seekdb_server.py |
| 266 | `tests/evals/run_evals.py` | `imports` | `src/core/engine/eval_flywheel.py` | imports eval_flywheel.py |
| 267 | `tests/evals/run_evals.py` | `imports` | `src/core/utils/structured_output_healer.py` | imports structured_output_healer.py |
| 268 | `tests/evals/run_evals.py` | `imports` | `src/core/routing/quarantine_sanitizer.py` | imports quarantine_sanitizer.py |
| 269 | `tests/evals/run_evals.py` | `imports` | `src/core/routing/hybrid_graph_retriever.py` | imports hybrid_graph_retriever.py |
| 270 | `tests/evals/run_evals.py` | `imports` | `src/factory/schema_definitions.py` | imports schema_definitions.py |
| 271 | `tests/evals/run_evals.py` | `imports` | `src/core/engine/worktree_swarm_manager.py` | imports worktree_swarm_manager.py |
| 272 | `tests/integration/test_deduplication.py` | `imports` | `src/core/pulse/daddylearns_pulse.py` | imports daddylearns_pulse.py |
| 273 | `tests/integration/test_harness.py` | `imports` | `src/core/engine/protocol.py` | imports protocol.py |
| 274 | `tests/integration/test_harness.py` | `imports` | `src/core/engine/harness.py` | imports harness.py |
| 275 | `tests/integration/test_prompt_compiler.py` | `imports` | `src/factory/prompt_compiler.py` | imports prompt_compiler.py |
| 276 | `tests/integration/test_wiki_orchestrator.py` | `imports` | `src/memory/ingestion/wiki_engine.py` | imports wiki_engine.py |
| 277 | `tests/integration/verify_co_learning.py` | `imports` | `src/core/services/trajectory_logger.py` | imports trajectory_logger.py |
| 278 | `tests/integration/verify_dreaming.py` | `imports` | `src/tools/file_ops.py` | imports file_ops.py |
| 279 | `tests/integration/verify_dreaming.py` | `imports` | `src/core/engine/dreaming_job.py` | imports dreaming_job.py |
| 280 | `tests/integration/verify_guardrail.py` | `imports` | `src/core/routing/execution_guardrail.py` | imports execution_guardrail.py |
| 281 | `tests/integration/verify_phase3_seekdb.py` | `imports` | `src/factory/vector_memory.py` | imports vector_memory.py |
| 282 | `tests/integration/verify_phase4_sandboxing.py` | `imports` | `src/core/services/handoff_orchestrator.py` | imports handoff_orchestrator.py |
| 283 | `tests/integration/verify_progressive_disclosure.py` | `imports` | `src/core/routing/intent_router.py` | imports intent_router.py |
| 284 | `tests/qa/test_ai_os_upgrades.py` | `imports` | `src/core/engine/os_data_layer.py` | imports os_data_layer.py |
| 285 | `tests/qa/test_ai_os_upgrades.py` | `imports` | `src/core/engine/harness.py` | imports harness.py |
| 286 | `tests/qa/test_ai_os_upgrades.py` | `imports` | `src/core/engine/protocol.py` | imports protocol.py |
| 287 | `tests/qa/test_ai_os_upgrades.py` | `imports` | `src/core/pulse/vram_orchestrator.py` | imports vram_orchestrator.py |
| 288 | `tests/qa/test_chrislabs_upgrades.py` | `imports` | `src/core/engine/os_data_layer.py` | imports os_data_layer.py |
| 289 | `tests/qa/test_chrislabs_upgrades.py` | `imports` | `src/core/pulse/vram_orchestrator.py` | imports vram_orchestrator.py |
| 290 | `tests/qa/test_wiki_taxonomy_and_linter.py` | `imports` | `src/memory/wiki_maintainer.py` | imports wiki_maintainer.py |
| 291 | `tests/qa/test_wiki_taxonomy_and_linter.py` | `imports` | `src/core/routing/hybrid_graph_retriever.py` | imports hybrid_graph_retriever.py |
| 292 | `tests/qa/test_wiki_taxonomy_and_linter.py` | `imports` | `src/dashboard/server.py` | imports server.py |
| 293 | `tests/qa/uat_ingestion.py` | `imports` | `src/memory/ingestion/orchestrator.py` | imports orchestrator.py |
| 294 | `tests/scratch/dry_run.py` | `imports` | `src/factory/dark_factory_orchestrator.py` | imports dark_factory_orchestrator.py |
| 295 | `tests/scratch/test_clarification.py` | `imports` | `src/factory/dark_factory_orchestrator.py` | imports dark_factory_orchestrator.py |
| 296 | `tests/scratch/test_context_map.py` | `imports` | `src/tools/generate_context_map.py` | imports generate_context_map.py |
| 297 | `tests/scratch/test_e2e.py` | `imports` | `src/factory/dark_factory_orchestrator.py` | imports dark_factory_orchestrator.py |
| 298 | `tests/scratch/test_e2e_visual.py` | `imports` | `src/factory/dark_factory_orchestrator.py` | imports dark_factory_orchestrator.py |
| 299 | `tests/scratch/test_mcp_maestro.py` | `imports` | `src/factory/dark_factory_orchestrator.py` | imports dark_factory_orchestrator.py |
| 300 | `tests/scratch/test_phase1.py` | `imports` | `src/factory/dark_factory_orchestrator.py` | imports dark_factory_orchestrator.py |
| 301 | `tests/scratch/test_phase1_prompt.py` | `imports` | `src/factory/prompt_compiler.py` | imports prompt_compiler.py |
| 302 | `tests/scratch/test_phase2.py` | `imports` | `src/factory/dark_factory_orchestrator.py` | imports dark_factory_orchestrator.py |
| 303 | `tests/scratch/test_phase2_otel.py` | `imports` | `src/factory/dark_factory_orchestrator.py` | imports dark_factory_orchestrator.py |
| 304 | `tests/scratch/test_phase2_routing.py` | `imports` | `src/factory/prompt_compiler.py` | imports prompt_compiler.py |
| 305 | `tests/scratch/test_phase3.py` | `imports` | `src/factory/dark_factory_orchestrator.py` | imports dark_factory_orchestrator.py |
| 306 | `tests/scratch/test_phase3_guardrail.py` | `imports` | `src/factory/dark_factory_orchestrator.py` | imports dark_factory_orchestrator.py |
| 307 | `tests/scratch/test_phase3_review.py` | `imports` | `src/factory/dark_factory_orchestrator.py` | imports dark_factory_orchestrator.py |
| 308 | `tests/scratch/test_phase4.py` | `imports` | `src/factory/dark_factory_orchestrator.py` | imports dark_factory_orchestrator.py |
| 309 | `tests/scratch/test_phase4_e2e.py` | `imports` | `src/factory/dark_factory_orchestrator.py` | imports dark_factory_orchestrator.py |
| 310 | `tests/scratch/test_phase4_qualitative.py` | `imports` | `src/factory/dark_factory_orchestrator.py` | imports dark_factory_orchestrator.py |
| 311 | `tests/scratch/test_phase6.py` | `imports` | `src/factory/dark_factory_orchestrator.py` | imports dark_factory_orchestrator.py |
| 312 | `tests/scratch/test_sandbox.py` | `imports` | `src/factory/validation_gates.py` | imports validation_gates.py |
| 313 | `tests/scratch/test_symbiotic.py` | `imports` | `src/factory/vector_memory.py` | imports vector_memory.py |
| 314 | `tests/scratch/test_symbiotic.py` | `imports` | `src/factory/dark_factory_orchestrator.py` | imports dark_factory_orchestrator.py |
| 315 | `tests/stress/stress_ingestion.py` | `imports` | `src/core/engine/harness.py` | imports harness.py |
| 316 | `tests/stress/stress_ingestion.py` | `imports` | `src/core/engine/protocol.py` | imports protocol.py |
| 317 | `tests/test_autonomous_4_phases.py` | `imports` | `src/core/engine/eval_flywheel.py` | imports eval_flywheel.py |
| 318 | `tests/test_autonomous_4_phases.py` | `imports` | `src/core/pulse/tldr_tech_scout.py` | imports tldr_tech_scout.py |
| 319 | `tests/test_autonomous_4_phases.py` | `imports` | `src/core/utils/grounding_validator.py` | imports grounding_validator.py |
| 320 | `tests/test_autonomous_4_phases.py` | `imports` | `src/dashboard/server.py` | imports server.py |
| 321 | `tests/test_ingestion_reporting.py` | `imports` | `src/core/mcp/seekdb_server.py` | imports seekdb_server.py |
| 322 | `tests/test_node_inspector_and_rsi.py` | `imports` | `src/core/engine/eval_flywheel.py` | imports eval_flywheel.py |
| 323 | `tests/test_node_inspector_and_rsi.py` | `imports` | `src/dashboard/server.py` | imports server.py |
| 324 | `tests/test_pillar_analytics.py` | `imports` | `src/dashboard/server.py` | imports server.py |
| 325 | `tests/test_pillar_analytics.py` | `imports` | `src/core/routing/hybrid_graph_retriever.py` | imports hybrid_graph_retriever.py |
| 326 | `tests/test_social.py` | `imports` | `src/core/pulse/daddylearns_pulse.py` | imports daddylearns_pulse.py |
| 327 | `tests/test_synthetic_harness.py` | `imports` | `tests/synthetic_fixtures.py` | imports synthetic_fixtures.py |
| 328 | `tests/test_unified_pillar_evolution.py` | `imports` | `src/core/routing/hybrid_graph_retriever.py` | imports hybrid_graph_retriever.py |
| 329 | `tests/test_unified_pillar_evolution.py` | `imports` | `src/core/utils/grounding_validator.py` | imports grounding_validator.py |
| 330 | `tests/test_unified_pillar_evolution.py` | `imports` | `src/dashboard/server.py` | imports server.py |
| 331 | `tests/test_worktree_swarm_manager.py` | `imports` | `src/core/engine/worktree_swarm_manager.py` | imports worktree_swarm_manager.py |
| 332 | `tools/post_pulses.py` | `imports` | `src/factory/dark_factory_orchestrator.py` | imports dark_factory_orchestrator.py |