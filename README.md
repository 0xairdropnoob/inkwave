# 🌊 InkWave — AI-Powered Multi-Agent Content Pipeline

> **Orchestrate multiple AI agents & LLMs to research, draft, edit, and publish high-quality content — automatically.**

InkWave is an open-source content automation platform that chains multiple AI agents (Hermes Agent, Claude Code, OpenCode) across multiple LLM backends (Claude, GPT, MiMo, DeepSeek, Gemini) to produce publication-ready content from a single prompt.

---

## ✨ Features

- **🤖 Multi-Agent Orchestration** — Research agent → Draft agent → Editor agent → Publisher agent
- **🧠 Multi-Model Router** — MiMo for research, Claude for drafting, GPT for editing
- **📝 Content Types** — Blog posts, X/Twitter threads, LinkedIn posts, newsletters
- **🔌 Agent Integrations** — Hermes Agent, Claude Code, OpenCode, Cursor
- **🌐 Web Research** — Auto-fetches sources, validates facts
- **📊 Quality Scoring** — Readability, factuality, and SEO scores
- **🔄 Multi-Language** — English, Chinese, Japanese, Indonesian, and more

---

## 🏗 Architecture


User Prompt → Orchestrator (Hermes) → Research (MiMo) → Draft (Claude) → Edit (GPT) → Publisher

## 📦 Supported Models

| Provider  | Models            | Role        |
|-----------|-------------------|-------------|
| **MiMo**  | MiMo V2.5         | Research    |
| **Claude**| Sonnet 4, Opus 4  | Drafting    |
| **GPT**   | GPT-4o, GPT-4.1   | Editing     |
| **DeepSeek** | DeepSeek-V3, R1 | Analysis  |
| **Gemini**| Gemini 2.5 Pro    | Translation |
| **Doubao**| Doubao Pro        | Summaries   |

## 🤖 Supported Agent Tools

- **Hermes Agent** — Primary orchestrator, manages sub-agent delegation
- **Claude Code** — Drafting and code generation
- **OpenCode** — PR review and quality gate
- **Codex** — Rapid prototyping
- **Cursor** — Interactive editing

## 🚀 Quick Start

bash
git clone https://github.com/0xairdropnoob/inkwave.git
cd inkwave
pip install -r requirements.txt
cp config/models.example.yaml config/models.yaml
python src/pipeline.py --prompt "Write about RAG architectures" --format blog

## 📊 Example Output


$ python src/pipeline.py --topic "AI Agents in 2026" --format blog

📡 Research Agent (MiMo V2.5) .......... DONE [4 sources, 2.3k words]
📝 Draft Agent (Claude Sonnet 4) ....... DONE [1,847 words]
🔍 Editor Agent (GPT-4o) ............... DONE [readability: 92/100]
✅ Final output saved: output/ai-agents-2026.md
⏱ Total time: 47.3s | Total cost: $0.14 (1/4)

## 📈 Monthly Stats

- ~450 pieces/month | ~8.2M tokens | ~$140/mo spend

## 📄 License

MIT
