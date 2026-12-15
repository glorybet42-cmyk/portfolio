# Aleksandr Sokolov — Portfolio

**AI Engineer | RAG & Evals | Self-hosted LLM (Qwen/Ollama) | AI Agents | n8n Automation | Python | Docker**

I build private AI solutions and automate business processes. My focus is on self-hosted systems that keep data under the client's control, measured quality (evals) and production readiness.

## About Me

Legal background (LLB, 2001) + hands-on AI engineering. I launch projects from idea to production: RAG pipelines, self-hosted LLM inference, AI agents, evals and security.

## What I can do for you

- 🧠 **Private AI assistant on your server** — RAG over your documents, zero cloud leaks
- 🧪 **Evals & AI security** — retrieval metrics, regression tests, ACL, prompt injection defense
- ⚙️ **Automate your workflows** — n8n, Telegram, REST API, webhooks
- 🚀 **AI-assisted development** — from idea to working MVP in weeks
- ⚖️ **Legal-tech expertise** — deep understanding of legal and accounting documents

## Key Skills

- **AI & RAG:** Self-hosted RAG, chunking, embeddings, Qdrant, reranking, Ollama, Qwen 7B/14B, BGE-M3, OCR (Tesseract)
- **Evals & AI Security:** retrieval metrics (hit@k, MRR), refusal accuracy, regression testing, ACL (role-based access), prompt injection sanitization, confidence threshold, pytest
- **AI-assisted Development:** Claude Code, ChatGPT, Codex-style workflows (spec → code → tests → review)
- **Automation:** n8n (self-hosted), Telegram Bot API, REST API, webhooks, JSON
- **Backend & Infra:** Python, Flask, PostgreSQL, Redis, Docker, Ubuntu, bash, Nginx, basic CI/CD
- **Product & QA:** Product Management, CustDev, JTBD, roadmap, SQL analytics, End-to-End testing (Playwright)

## Projects

### 🤖 Private AI Assistant for Lawyers
Fully autonomous RAG system for legal/accounting documents (PDF, DOCX, TXT, scans). On-Premise, Zero-Leak: no external APIs.
- Pipeline: OCR → chunking → embeddings → Qdrant → reranking → self-hosted Qwen 7B/14B (Ollama / OpenAI-compatible API)
- Evals: retrieval metrics, refusal accuracy, regression testing
- Security: ACL by roles, prompt injection sanitization, grounding prompt
- Packaging: 2 tariffs (Lite 7B / Pro 14B), licensing, one-click installer, 7 Playwright tests

👉 Live: [ai.ceny24.by](https://ai.ceny24.by)  
`Python · Docker · Streamlit · Qdrant · Ollama · BGE-M3 · Tesseract`

### 🧪 RAG Evals & Security — Practical Case
Test assignment for internal knowledge-base RAG assistant. Built eval pipeline and fixed security/retrieval issues:
- `acl_leak_rate`: 0.133 → 0.000
- `refusal_accuracy`: 0.000 → 0.500
- `hit@1`: 0.750 → 0.833
- `mrr`: 0.847 → 0.875
- `pytest`: 4 passed

👉 Code & notes: [projects/rag-evals-test](./projects/rag-evals-test)  
`Python · Evals · ACL · Prompt Injection · Docker · pytest`

### 🛒 Ceny24.by — Two-sided Marketplace
Marketplace with geo-search, chat, push notifications, and blind auctions. Built from scratch using AI-assisted development.  
`Python · PostgreSQL · Redis · Docker`  
👉 Live: [ceny24.by](https://ceny24.by)

### ⛅ Weather Telegram Bot
Automated daily weather forecast sent to Telegram via self-hosted n8n.  
`n8n · Telegram API`

### 💼 Job Search Agent
Agent that parses vacancies, filters them via LLM, and sends results to Telegram.  
`Python · LLM · Telegram API`

## Currently

- 🚀 Open to roles: **AI Engineer / LLM Engineer / AI Product Engineer** (remote / Minsk)
- 🛠 Building new RAG/agent projects and improving portfolio
- 💼 Available for client work on Private AI Assistant

## Contacts

- 📧 Email: glorybet423@gmail.com
- 💬 Telegram: [@alexof216](https://t.me/alexof216)
- 💼 LinkedIn: Aleksandr Sokolov
- 🌐 Product: [ai.ceny24.by](https://ai.ceny24.by)
