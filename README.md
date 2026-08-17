# Agent-Voxx — Local AI Model & Agent Workspace

> A local-first AI workspace for experimenting with open-source language, vision, embedding and generative models and integrating them into practical AI services.

## Overview

Agent-Voxx is an experimental AI engineering workspace focused on **local inference, model management and agent-oriented services**. The repository provides scripts and service modules for downloading and organizing models so they can be reused by downstream AI applications.

The project is intentionally local-first: models can be stored in a dedicated model directory and exposed through reusable services instead of being tied to a single notebook or application.

## AI Focus

- Local LLM inference
- AI agent building blocks
- Model lifecycle and local model storage
- Embeddings and semantic retrieval
- Computer vision / multimodal experimentation
- Generative AI pipelines
- Reusable Python AI services

## Model Families

The workspace is designed to support open-source models such as:

- **Qwen** — general-purpose and coding LLMs
- **Qwen-VL** — multimodal / vision-language workloads
- **BGE-M3** — multilingual embeddings
- **FLUX** — image generation

Model choices are configuration-dependent and can evolve as the project develops.

## Repository Structure

```text
agent-Voxx/
├── services/              # Reusable AI model/service implementations
├── requirements/          # Dependency definitions
├── download_models.py     # Model download / preparation utility
├── requirements.txt       # Python dependencies
└── .gitignore
```

## Engineering Direction

The goal is to evolve the workspace toward a reusable architecture where AI models are treated as **services with clear interfaces** and can be composed into larger systems:

```text
User Request
     ↓
Agent / Orchestrator
     ↓
AI Service
     ↓
Local Model
     ↓
Structured Result
     ↓
Application / API
```

This approach makes local models easier to test, replace and integrate into production-oriented AI applications.

## Getting Started

### 1. Clone

```bash
git clone https://github.com/Bouchask/agent-Voxx.git
cd agent-Voxx
```

### 2. Create an environment

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Prepare models

Review `download_models.py` and configure the model storage location before downloading large model weights.

```bash
python download_models.py
```

> Model weights are intentionally not committed to Git. Use local storage or an external model volume for large checkpoints.

## Design Principles

- **Local-first:** minimize unnecessary dependence on hosted inference.
- **Modular:** model-specific logic stays inside reusable services.
- **Replaceable:** model providers and checkpoints should be replaceable without rewriting the application layer.
- **Resource-aware:** large models should be loaded only when required.
- **Integration-ready:** services should be usable from APIs, agents and larger AI applications.

## Roadmap

- [ ] Standardize service interfaces
- [ ] Add model health and capability metadata
- [ ] Add unified inference configuration
- [ ] Add structured logging and evaluation utilities
- [ ] Add API layer for selected services
- [ ] Integrate with MCP / agent orchestration workflows
- [ ] Add reproducible benchmarks for local inference

## Author

**Yahya Bouchak** — Master's student in Information Systems & Artificial Intelligence (SIIA)

Interested in **AI Engineering, Generative AI, LLMs, AI Agents, Machine Learning and applied AI systems**.
